# Jarvis Scalper EA v1.0

## Installation Guide (MT4)

### Step 1: Copy the EA file
1. Open MT4 on your PC
2. Click **File → Open Data Folder**
3. Navigate to `MQL4/Experts/`
4. Copy `JarvisScalper.mq4` into this folder

### Step 2: Compile the EA
1. In MT4, press **F4** to open MetaEditor (or go to Tools → MetaQuotes Language Editor)
2. In MetaEditor, click **File → Open** and select `JarvisScalper.mq4`
3. Press **F7** (or click Compile)
4. You should see "0 errors, 0 warnings" at the bottom
5. Close MetaEditor

### Step 3: Attach EA to Charts
You need to attach the EA to **3 separate charts** — one for each instrument:

1. **Open 3 charts:** EUR/USD, GBP/USD, XAU/USD (Gold)
   - Right-click in Market Watch → Show All
   - Drag each pair onto the chart area
2. Set all 3 charts to **M5 timeframe** (5-minute)
3. For each chart:
   - Go to **Navigator** panel (Ctrl+N)
   - Expand **Expert Advisors**
   - Drag **JarvisScalper** onto the chart
   - In the popup, go to **Common** tab:
     - ✅ Allow live trading
     - ✅ Allow DLL imports
   - Click **OK**

### Step 4: Enable Auto Trading
- Click the **AutoTrading** button in the toolbar (should show green)
- You should see a smiley face 😊 on each chart (top-right corner)
- If it shows a sad face ☹️, auto trading is not enabled

### Step 5: Verify
- Go to **Experts** tab at the bottom of MT4
- You should see: "JARVIS SCALPER v1.0 - Initialized"
- The EA will start scanning for trade signals during London/NY sessions

## Settings (Default — optimized for $300 account)

| Setting | Default | Description |
|---------|---------|-------------|
| RiskPercent | 2.0% | Max risk per trade |
| DailyLossLimit | 5.0% | Kill switch — stops all trading |
| RiskRewardRatio | 1.5 | Target 1.5x reward for every 1x risk |
| MaxOpenTrades | 3 | Per instrument |
| MaxSpreadPips | 3.0 | Won't trade if spread too wide |
| StopLossPips_FX | 15 | SL for EUR/USD, GBP/USD |
| StopLossPips_Gold | 50 | SL for XAU/USD (bigger moves) |
| UseTrailingStop | true | Locks in profits as price moves |

## Strategy
- **EMA 8/21 Crossover** — catches momentum shifts
- **RSI Confirmation** — filters false signals
- **ATR Volatility Filter** — only trades when there's enough movement
- **Session Filter** — London & NY sessions only (best liquidity)
- **Trailing Stop** — locks in profits on winning trades
- **Kill Switch** — shuts down if daily loss exceeds 5%

## Safety Features
- 2% max risk per trade (never more)
- 5% daily loss kill switch (closes all trades)
- Max 3 simultaneous trades per instrument
- Spread filter (won't enter on high spread)
- Auto position sizing (adjusts as equity changes)
- Extra safety cap: won't risk more than 3% even if calculation error

## Important Notes
- MT4 must be **running 24/5** for the EA to trade
- Don't close MT4 or the charts with the EA attached
- Check the **Experts** tab regularly for trade logs
- Markets are closed on weekends (Sat-Sun)
- Consider a VPS ($5/month) for uninterrupted operation
