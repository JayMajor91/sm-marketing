#!/bin/bash

# AI Automation Landing Page - Vercel Deployment Script
# Created for Jay Franks by Sarah Drasner

echo "🚀 Deploying AI Automation Landing Page to Vercel..."
echo ""

# Check if Vercel CLI is installed
if ! command -v vercel &> /dev/null; then
    echo "❌ Vercel CLI not found. Installing..."
    npm install -g vercel
fi

# Install dependencies if not already installed
if [ ! -d "node_modules" ]; then
    echo "📦 Installing dependencies..."
    npm install
fi

# Build and test locally first
echo "🔨 Building project..."
npm run build

if [ $? -eq 0 ]; then
    echo "✅ Build successful!"
    echo ""
    echo "🌐 Deploying to Vercel..."
    
    # Deploy to Vercel
    vercel --prod
    
    echo ""
    echo "🎉 Deployment complete!"
    echo ""
    echo "📋 Post-deployment checklist:"
    echo "  1. Update contact information in pages/index.tsx"
    echo "  2. Add your geographic coordinates to schema markup"  
    echo "  3. Configure form submission handling"
    echo "  4. Set up custom domain in Vercel dashboard"
    echo "  5. Test on mobile devices"
    echo ""
    echo "🔍 SEO Next Steps:"
    echo "  1. Submit to Google Search Console"
    echo "  2. Create Google Business Profile"
    echo "  3. Set up Google Analytics"
    echo "  4. Monitor Core Web Vitals"
    echo ""
    echo "🎯 Your AI automation landing page is now live!"
    
else
    echo "❌ Build failed. Please check the errors above."
    exit 1
fi