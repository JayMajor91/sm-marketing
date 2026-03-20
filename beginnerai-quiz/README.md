# BeginnerAI Quiz

An interactive web app to assess AI marketing proficiency and capture leads for BeginnerAI.

## 🚀 Live Demo

**Primary URL:** https://beginnerai-quiz.vercel.app

## ✨ Features

- **Clean, Modern Design**: Dark theme with BeginnerAI branding and gradient accents
- **Progressive Quiz**: 10 comprehensive questions about AI marketing experience
- **Smart Scoring**: 0-40 point system with intelligent categorization
- **Lead Capture**: Email and name collection gate before showing results
- **Three-Tier Assessment**:
  - 🟢 **Beginner** (0-13 points): Just starting their AI journey
  - 🟡 **Intermediate** (14-27 points): Solid foundation, ready to advance
  - 🔴 **Advanced** (28-40 points): AI power users and experts
- **Webhook Integration**: Configurable endpoint for lead data collection
- **Mobile Responsive**: Works seamlessly on all devices
- **Smooth UX**: Progress bar, transitions, and intuitive flow

## 🧠 Quiz Content

The quiz covers essential AI marketing competencies:
- AI tool usage frequency and variety
- Marketing-specific AI applications
- Automation and workflow experience
- Content creation comfort level
- Data analysis capabilities
- Prompting skills
- Implementation experience
- Learning approaches and challenges

## 🔧 Technical Details

- **Framework**: Pure HTML/CSS/JavaScript (no external dependencies)
- **Hosting**: Vercel static deployment
- **Build Process**: Node.js script for webhook URL configuration
- **Responsive**: Mobile-first design with CSS Grid/Flexbox
- **Performance**: Optimized for fast loading and smooth interactions

## 📊 Data Collection

When users complete the quiz, the following data is sent to the configured webhook:

```json
{
  "name": "User's Full Name",
  "email": "user@example.com", 
  "score": 25,
  "level": "Intermediate",
  "answers": [2, 3, 2, 1, 3, 2, 3, 2, 1, 3],
  "timestamp": "2026-03-08T07:00:00.000Z"
}
```

## 🛠 Configuration

### Webhook URL
Set the `WEBHOOK_URL` environment variable in Vercel to capture quiz submissions:

1. Go to your Vercel project settings
2. Navigate to Environment Variables
3. Add `WEBHOOK_URL` with your endpoint URL
4. Redeploy the application

### Local Development

```bash
# Clone the repository
git clone <repository-url>
cd beginnerai-quiz

# Install dependencies
npm install

# Run locally
npm run dev

# Build for production
npm run build
```

## 📱 Deployment

The app is configured for seamless Vercel deployment:

```bash
# Deploy to Vercel
npx vercel --prod

# Or with custom webhook URL
WEBHOOK_URL=https://your-webhook.com npx vercel --prod
```

## 🎨 Customization

The quiz can be easily customized by modifying:
- **Questions**: Update the HTML question sections
- **Scoring**: Adjust the categorization logic in `categorizeUser()`
- **Branding**: Modify CSS variables for colors and fonts
- **Content**: Update result descriptions and recommendations

## 📈 Analytics

Consider adding analytics tracking for:
- Quiz completion rates
- Question abandonment points
- Result distribution
- User engagement metrics

---

Built with ❤️ for BeginnerAI - AI Education for Marketers