const fs = require('fs');
const path = require('path');

// Read the HTML file
const htmlPath = path.join(__dirname, 'index.html');
let htmlContent = fs.readFileSync(htmlPath, 'utf8');

// Replace the webhook URL placeholder with environment variable
const webhookUrl = process.env.WEBHOOK_URL || 'https://webhook.site/your-webhook-url-here';
htmlContent = htmlContent.replace('WEBHOOK_URL_PLACEHOLDER', webhookUrl);

// Write the updated content to a dist folder
const distDir = path.join(__dirname, 'dist');
if (!fs.existsSync(distDir)) {
    fs.mkdirSync(distDir);
}

fs.writeFileSync(path.join(distDir, 'index.html'), htmlContent);
console.log('Build completed! Webhook URL configured:', webhookUrl);