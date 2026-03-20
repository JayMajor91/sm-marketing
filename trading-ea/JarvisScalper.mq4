//+------------------------------------------------------------------+
//|                                               JarvisScalper.mq4  |
//|                         Built by Jarvis for Jay Franks            |
//|                         SM Marketing AI Trading Division          |
//+------------------------------------------------------------------+
#property copyright "Jarvis AI - SM Marketing"
#property version   "1.00"
#property strict

//+------------------------------------------------------------------+
//| INPUTS - Adjustable Parameters                                    |
//+------------------------------------------------------------------+

// ── Risk Management ──
input double RiskPercent        = 2.0;    // Max risk per trade (% of equity)
input double DailyLossLimit     = 5.0;    // Max daily loss (% of equity) - kill switch
input double MaxSpreadPips      = 3.0;    // Max spread allowed to enter (pips)
input int    MaxOpenTrades      = 3;      // Max simultaneous open trades
input int    MagicNumber        = 77777;  // EA identifier

// ── Take Profit & Stop Loss ──
input double RiskRewardRatio    = 1.5;    // Reward:Risk ratio (1.5 = risk $6 to make $9)
input double StopLossPips_FX    = 15.0;   // Stop loss in pips for Forex pairs
input double StopLossPips_Gold  = 50.0;   // Stop loss in pips for Gold (XAU/USD)

// ── Session Filter (Server Time - adjust for your broker) ──
input int    LondonOpen         = 8;      // London session start (server hour)
input int    LondonClose        = 17;     // London session end
input int    NewYorkOpen        = 13;     // NY session start (server hour)  
input int    NewYorkClose       = 22;     // NY session end

// ── Strategy Parameters ──
input int    EMA_Fast           = 8;      // Fast EMA period
input int    EMA_Slow           = 21;     // Slow EMA period
input int    RSI_Period         = 14;     // RSI period
input double RSI_Overbought     = 70.0;   // RSI overbought level
input double RSI_Oversold       = 30.0;   // RSI oversold level
input int    ATR_Period         = 14;     // ATR period for volatility
input ENUM_TIMEFRAMES Timeframe = PERIOD_M5; // Trading timeframe

// ── Trailing Stop ──
input bool   UseTrailingStop    = true;   // Enable trailing stop
input double TrailingStopPips_FX   = 10.0; // Trailing stop for FX (pips)
input double TrailingStopPips_Gold = 30.0; // Trailing stop for Gold (pips)

//+------------------------------------------------------------------+
//| GLOBAL VARIABLES                                                  |
//+------------------------------------------------------------------+
double       DayStartEquity;
datetime     CurrentDay;
int          TradesToday;
int          WinsToday;
int          LossesToday;
bool         KillSwitchActive;
double       PointMultiplier;

//+------------------------------------------------------------------+
//| Expert initialization                                             |
//+------------------------------------------------------------------+
int OnInit()
{
   DayStartEquity = AccountEquity();
   CurrentDay = iTime(Symbol(), PERIOD_D1, 0);
   TradesToday = 0;
   WinsToday = 0;
   LossesToday = 0;
   KillSwitchActive = false;
   
   // Determine point multiplier (3/5 digit brokers)
   if(Digits == 3 || Digits == 5)
      PointMultiplier = 10.0;
   else
      PointMultiplier = 1.0;
   
   Print("╔══════════════════════════════════════════╗");
   Print("║   JARVIS SCALPER v1.0 - Initialized     ║");
   Print("║   Risk: ", RiskPercent, "% | R:R: 1:", RiskRewardRatio, "       ║");
   Print("║   Daily Loss Limit: ", DailyLossLimit, "%              ║");
   Print("║   Symbol: ", Symbol(), "                    ║");
   Print("╚══════════════════════════════════════════╝");
   
   return(INIT_SUCCEEDED);
}

//+------------------------------------------------------------------+
//| Expert deinitialization                                           |
//+------------------------------------------------------------------+
void OnDeinit(const int reason)
{
   Print("Jarvis Scalper shutting down. Reason: ", reason);
   Print("Today's stats: ", TradesToday, " trades | ", WinsToday, " wins | ", LossesToday, " losses");
}

//+------------------------------------------------------------------+
//| Expert tick function                                              |
//+------------------------------------------------------------------+
void OnTick()
{
   // ── New Day Reset ──
   datetime today = iTime(Symbol(), PERIOD_D1, 0);
   if(today != CurrentDay)
   {
      Print("═══ NEW TRADING DAY ═══ Equity: $", DoubleToString(AccountEquity(), 2));
      DayStartEquity = AccountEquity();
      CurrentDay = today;
      TradesToday = 0;
      WinsToday = 0;
      LossesToday = 0;
      KillSwitchActive = false;
   }
   
   // ── Kill Switch Check ──
   if(CheckKillSwitch())
      return;
   
   // ── Manage Open Trades (trailing stop) ──
   ManageOpenTrades();
   
   // ── Check for closed trades (win/loss counting) ──
   CountClosedTrades();
   
   // ── Session Filter ──
   if(!IsWithinTradingSession())
      return;
   
   // ── Max Open Trades Check ──
   if(CountMyTrades() >= MaxOpenTrades)
      return;
   
   // ── Spread Filter ──
   if(!IsSpreadAcceptable())
      return;
   
   // ── Only check on new bar ──
   if(!IsNewBar())
      return;
   
   // ── Generate Signal ──
   int signal = GetTradeSignal();
   
   // ── Execute Trade ──
   if(signal == 1)  // BUY
      ExecuteTrade(OP_BUY);
   else if(signal == -1)  // SELL
      ExecuteTrade(OP_SELL);
}

//+------------------------------------------------------------------+
//| KILL SWITCH - Stops all trading if daily loss exceeded            |
//+------------------------------------------------------------------+
bool CheckKillSwitch()
{
   if(KillSwitchActive)
      return true;
   
   double currentEquity = AccountEquity();
   double dailyLoss = (DayStartEquity - currentEquity) / DayStartEquity * 100.0;
   
   if(dailyLoss >= DailyLossLimit)
   {
      KillSwitchActive = true;
      Print("🚨 KILL SWITCH ACTIVATED! Daily loss: ", DoubleToString(dailyLoss, 2), 
            "% | Equity: $", DoubleToString(currentEquity, 2));
      
      // Close all open trades
      CloseAllTrades();
      return true;
   }
   
   return false;
}

//+------------------------------------------------------------------+
//| SESSION FILTER - Only trade during London/NY sessions             |
//+------------------------------------------------------------------+
bool IsWithinTradingSession()
{
   int currentHour = TimeHour(TimeCurrent());
   
   // London session
   if(currentHour >= LondonOpen && currentHour < LondonClose)
      return true;
   
   // New York session
   if(currentHour >= NewYorkOpen && currentHour < NewYorkClose)
      return true;
   
   return false;
}

//+------------------------------------------------------------------+
//| SPREAD FILTER                                                     |
//+------------------------------------------------------------------+
bool IsSpreadAcceptable()
{
   double spreadPips = MarketInfo(Symbol(), MODE_SPREAD) / PointMultiplier;
   
   // Gold gets wider spread allowance
   double maxSpread = MaxSpreadPips;
   if(StringFind(Symbol(), "XAU") >= 0 || StringFind(Symbol(), "GOLD") >= 0)
      maxSpread = MaxSpreadPips * 3.0;  // Allow 3x spread for gold
   
   if(spreadPips > maxSpread)
      return false;
   
   return true;
}

//+------------------------------------------------------------------+
//| NEW BAR DETECTION                                                 |
//+------------------------------------------------------------------+
bool IsNewBar()
{
   static datetime lastBarTime = 0;
   datetime currentBarTime = iTime(Symbol(), Timeframe, 0);
   
   if(currentBarTime != lastBarTime)
   {
      lastBarTime = currentBarTime;
      return true;
   }
   return false;
}

//+------------------------------------------------------------------+
//| TRADE SIGNAL GENERATION                                           |
//| Strategy: EMA Crossover + RSI Confirmation + ATR Volatility      |
//+------------------------------------------------------------------+
int GetTradeSignal()
{
   // ── Get indicator values ──
   double emaFast0 = iMA(Symbol(), Timeframe, EMA_Fast, 0, MODE_EMA, PRICE_CLOSE, 0);
   double emaFast1 = iMA(Symbol(), Timeframe, EMA_Fast, 0, MODE_EMA, PRICE_CLOSE, 1);
   double emaSlow0 = iMA(Symbol(), Timeframe, EMA_Slow, 0, MODE_EMA, PRICE_CLOSE, 0);
   double emaSlow1 = iMA(Symbol(), Timeframe, EMA_Slow, 0, MODE_EMA, PRICE_CLOSE, 1);
   
   double rsi = iRSI(Symbol(), Timeframe, RSI_Period, PRICE_CLOSE, 0);
   double rsiPrev = iRSI(Symbol(), Timeframe, RSI_Period, PRICE_CLOSE, 1);
   
   double atr = iATR(Symbol(), Timeframe, ATR_Period, 0);
   double atrAvg = 0;
   for(int i = 0; i < 20; i++)
      atrAvg += iATR(Symbol(), Timeframe, ATR_Period, i);
   atrAvg /= 20.0;
   
   // ── Price action confirmation ──
   double close0 = iClose(Symbol(), Timeframe, 0);
   double close1 = iClose(Symbol(), Timeframe, 1);
   double close2 = iClose(Symbol(), Timeframe, 2);
   
   // ── BUY SIGNAL ──
   // EMA fast crosses above slow + RSI coming from oversold zone + volatility present
   if(emaFast0 > emaSlow0 && emaFast1 <= emaSlow1)  // Fresh crossover
   {
      if(rsi > RSI_Oversold && rsi < 60)  // RSI not overbought
      {
         if(atr > atrAvg * 0.7)  // Minimum volatility
         {
            if(close0 > close1)  // Bullish candle confirmation
            {
               Print("📈 BUY SIGNAL: EMA cross up + RSI ", DoubleToString(rsi, 1), 
                     " + ATR ", DoubleToString(atr/Point, 1));
               return 1;
            }
         }
      }
   }
   
   // ── SELL SIGNAL ──
   // EMA fast crosses below slow + RSI coming from overbought zone + volatility present
   if(emaFast0 < emaSlow0 && emaFast1 >= emaSlow1)  // Fresh crossover
   {
      if(rsi < RSI_Overbought && rsi > 40)  // RSI not oversold
      {
         if(atr > atrAvg * 0.7)  // Minimum volatility
         {
            if(close0 < close1)  // Bearish candle confirmation
            {
               Print("📉 SELL SIGNAL: EMA cross down + RSI ", DoubleToString(rsi, 1), 
                     " + ATR ", DoubleToString(atr/Point, 1));
               return -1;
            }
         }
      }
   }
   
   // ── ADDITIONAL: RSI Bounce Entries (momentum scalps) ──
   // Buy on RSI bouncing off oversold
   if(rsiPrev < RSI_Oversold && rsi > RSI_Oversold && emaFast0 > emaSlow0)
   {
      if(close0 > close1 && atr > atrAvg * 0.5)
      {
         Print("📈 BUY SIGNAL (RSI bounce): RSI ", DoubleToString(rsi, 1));
         return 1;
      }
   }
   
   // Sell on RSI dropping from overbought
   if(rsiPrev > RSI_Overbought && rsi < RSI_Overbought && emaFast0 < emaSlow0)
   {
      if(close0 < close1 && atr > atrAvg * 0.5)
      {
         Print("📉 SELL SIGNAL (RSI bounce): RSI ", DoubleToString(rsi, 1));
         return -1;
      }
   }
   
   return 0;  // No signal
}

//+------------------------------------------------------------------+
//| POSITION SIZING - Risk-based lot calculation                      |
//+------------------------------------------------------------------+
double CalculateLotSize(double slPips)
{
   double equity = AccountEquity();
   double riskAmount = equity * (RiskPercent / 100.0);
   
   double tickValue = MarketInfo(Symbol(), MODE_TICKVALUE);
   double tickSize = MarketInfo(Symbol(), MODE_TICKSIZE);
   double point = MarketInfo(Symbol(), MODE_POINT);
   
   if(tickValue == 0 || tickSize == 0 || point == 0)
      return 0.01;  // Minimum lot as fallback
   
   // Calculate pip value per lot
   double pipValue = (tickValue * Point) / tickSize;
   
   // Calculate lot size
   double lotSize = riskAmount / (slPips * PointMultiplier * pipValue);
   
   // Apply broker limits
   double minLot = MarketInfo(Symbol(), MODE_MINLOT);
   double maxLot = MarketInfo(Symbol(), MODE_MAXLOT);
   double lotStep = MarketInfo(Symbol(), MODE_LOTSTEP);
   
   // Round to lot step
   lotSize = MathFloor(lotSize / lotStep) * lotStep;
   
   // Enforce limits
   if(lotSize < minLot) lotSize = minLot;
   if(lotSize > maxLot) lotSize = maxLot;
   
   // Safety: never risk more than 3% even if calculation is wrong
   if(lotSize * slPips * PointMultiplier * pipValue > equity * 0.03)
      lotSize = minLot;
   
   return lotSize;
}

//+------------------------------------------------------------------+
//| EXECUTE TRADE                                                     |
//+------------------------------------------------------------------+
void ExecuteTrade(int orderType)
{
   // Determine SL pips based on instrument
   double slPips = StopLossPips_FX;
   if(StringFind(Symbol(), "XAU") >= 0 || StringFind(Symbol(), "GOLD") >= 0)
      slPips = StopLossPips_Gold;
   
   // Calculate lot size
   double lotSize = CalculateLotSize(slPips);
   if(lotSize <= 0) return;
   
   // Calculate SL and TP prices
   double slPoints = slPips * PointMultiplier * Point;
   double tpPoints = slPips * RiskRewardRatio * PointMultiplier * Point;
   
   double price, sl, tp;
   int slippage = 3;
   
   if(orderType == OP_BUY)
   {
      price = Ask;
      sl = price - slPoints;
      tp = price + tpPoints;
   }
   else  // OP_SELL
   {
      price = Bid;
      sl = price + slPoints;
      tp = price - tpPoints;
   }
   
   // Normalize prices
   price = NormalizeDouble(price, Digits);
   sl = NormalizeDouble(sl, Digits);
   tp = NormalizeDouble(tp, Digits);
   
   // Build comment
   string comment = "Jarvis|" + Symbol() + "|" + 
                    DoubleToString(RiskPercent, 1) + "%risk";
   
   // Send order
   int ticket = OrderSend(Symbol(), orderType, lotSize, price, slippage, sl, tp, 
                          comment, MagicNumber, 0, 
                          orderType == OP_BUY ? clrGreen : clrRed);
   
   if(ticket > 0)
   {
      TradesToday++;
      string direction = orderType == OP_BUY ? "BUY" : "SELL";
      Print("✅ ", direction, " ORDER PLACED | Ticket: ", ticket,
            " | Lots: ", DoubleToString(lotSize, 2),
            " | SL: ", DoubleToString(sl, Digits),
            " | TP: ", DoubleToString(tp, Digits),
            " | Risk: $", DoubleToString(AccountEquity() * RiskPercent / 100, 2));
   }
   else
   {
      int err = GetLastError();
      Print("❌ ORDER FAILED | Error: ", err, " - ", ErrorDescription(err));
   }
}

//+------------------------------------------------------------------+
//| MANAGE OPEN TRADES - Trailing stop                                |
//+------------------------------------------------------------------+
void ManageOpenTrades()
{
   if(!UseTrailingStop) return;
   
   for(int i = OrdersTotal() - 1; i >= 0; i--)
   {
      if(!OrderSelect(i, SELECT_BY_POS, MODE_TRADES)) continue;
      if(OrderMagicNumber() != MagicNumber) continue;
      if(OrderSymbol() != Symbol()) continue;
      
      double trailPips = TrailingStopPips_FX;
      if(StringFind(Symbol(), "XAU") >= 0 || StringFind(Symbol(), "GOLD") >= 0)
         trailPips = TrailingStopPips_Gold;
      
      double trailPoints = trailPips * PointMultiplier * Point;
      
      if(OrderType() == OP_BUY)
      {
         double newSL = Bid - trailPoints;
         newSL = NormalizeDouble(newSL, Digits);
         
         if(Bid - OrderOpenPrice() > trailPoints)  // In profit by at least trail distance
         {
            if(newSL > OrderStopLoss())
            {
               if(OrderModify(OrderTicket(), OrderOpenPrice(), newSL, OrderTakeProfit(), 0, clrGreen))
                  Print("📈 Trailing stop moved UP to ", DoubleToString(newSL, Digits));
            }
         }
      }
      else if(OrderType() == OP_SELL)
      {
         double newSL = Ask + trailPoints;
         newSL = NormalizeDouble(newSL, Digits);
         
         if(OrderOpenPrice() - Ask > trailPoints)  // In profit by at least trail distance
         {
            if(newSL < OrderStopLoss() || OrderStopLoss() == 0)
            {
               if(OrderModify(OrderTicket(), OrderOpenPrice(), newSL, OrderTakeProfit(), 0, clrRed))
                  Print("📉 Trailing stop moved DOWN to ", DoubleToString(newSL, Digits));
            }
         }
      }
   }
}

//+------------------------------------------------------------------+
//| COUNT MY OPEN TRADES                                              |
//+------------------------------------------------------------------+
int CountMyTrades()
{
   int count = 0;
   for(int i = OrdersTotal() - 1; i >= 0; i--)
   {
      if(!OrderSelect(i, SELECT_BY_POS, MODE_TRADES)) continue;
      if(OrderMagicNumber() == MagicNumber && OrderSymbol() == Symbol())
         count++;
   }
   return count;
}

//+------------------------------------------------------------------+
//| COUNT CLOSED TRADES TODAY                                         |
//+------------------------------------------------------------------+
void CountClosedTrades()
{
   static int lastHistoryCount = 0;
   int historyCount = OrdersHistoryTotal();
   
   if(historyCount == lastHistoryCount) return;
   
   // Check new closed orders
   for(int i = historyCount - 1; i >= lastHistoryCount; i--)
   {
      if(!OrderSelect(i, SELECT_BY_POS, MODE_HISTORY)) continue;
      if(OrderMagicNumber() != MagicNumber) continue;
      if(OrderCloseTime() < iTime(Symbol(), PERIOD_D1, 0)) continue;
      
      double profit = OrderProfit() + OrderSwap() + OrderCommission();
      if(profit > 0)
      {
         WinsToday++;
         Print("🟢 WIN: $", DoubleToString(profit, 2), 
               " | W/L today: ", WinsToday, "/", LossesToday);
      }
      else
      {
         LossesToday++;
         Print("🔴 LOSS: $", DoubleToString(profit, 2), 
               " | W/L today: ", WinsToday, "/", LossesToday);
      }
   }
   
   lastHistoryCount = historyCount;
}

//+------------------------------------------------------------------+
//| CLOSE ALL TRADES (Kill Switch)                                    |
//+------------------------------------------------------------------+
void CloseAllTrades()
{
   for(int i = OrdersTotal() - 1; i >= 0; i--)
   {
      if(!OrderSelect(i, SELECT_BY_POS, MODE_TRADES)) continue;
      if(OrderMagicNumber() != MagicNumber) continue;
      
      if(OrderType() == OP_BUY)
         OrderClose(OrderTicket(), OrderLots(), Bid, 3, clrRed);
      else if(OrderType() == OP_SELL)
         OrderClose(OrderTicket(), OrderLots(), Ask, 3, clrRed);
   }
   
   Print("🚨 ALL TRADES CLOSED - Kill switch activated");
}

//+------------------------------------------------------------------+
//| ERROR DESCRIPTION HELPER                                          |
//+------------------------------------------------------------------+
string ErrorDescription(int errorCode)
{
   switch(errorCode)
   {
      case 0:   return "No error";
      case 1:   return "No error but result unknown";
      case 2:   return "Common error";
      case 3:   return "Invalid trade parameters";
      case 4:   return "Trade server is busy";
      case 5:   return "Old version of client terminal";
      case 6:   return "No connection to trade server";
      case 7:   return "Not enough rights";
      case 8:   return "Too frequent requests";
      case 9:   return "Malfunctional trade operation";
      case 64:  return "Account disabled";
      case 65:  return "Invalid account";
      case 128: return "Trade timeout";
      case 129: return "Invalid price";
      case 130: return "Invalid stops";
      case 131: return "Invalid trade volume";
      case 132: return "Market is closed";
      case 133: return "Trade is disabled";
      case 134: return "Not enough money";
      case 135: return "Price changed";
      case 136: return "Off quotes";
      case 137: return "Broker is busy";
      case 138: return "Requote";
      case 139: return "Order is locked";
      case 140: return "Buy only allowed";
      case 141: return "Too many requests";
      case 145: return "Modification denied - order too close to market";
      case 146: return "Trade context is busy";
      case 147: return "Expirations denied by broker";
      case 148: return "Too many open/pending orders";
      default:  return "Unknown error (" + IntegerToString(errorCode) + ")";
   }
}
//+------------------------------------------------------------------+
