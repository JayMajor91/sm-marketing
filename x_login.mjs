import { chromium } from 'playwright';

const browser = await chromium.launch({ headless: true });
const context = await browser.newContext({
  userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
  viewport: { width: 1280, height: 800 }
});
const page = await context.newPage();

try {
  // Go to X login
  console.log('Navigating to X login...');
  await page.goto('https://x.com/i/flow/login', { waitUntil: 'networkidle', timeout: 30000 });
  await page.waitForTimeout(3000);
  
  // Screenshot to see what we're dealing with
  await page.screenshot({ path: '/tmp/x_login_1.png' });
  console.log('Screenshot saved: /tmp/x_login_1.png');
  
  // Look for username input
  const usernameInput = await page.locator('input[autocomplete="username"]').first();
  if (await usernameInput.isVisible()) {
    console.log('Found username input, typing...');
    await usernameInput.fill('beginner_ai_');
    await page.waitForTimeout(1000);
    
    // Click Next
    const nextButton = await page.locator('button:has-text("Next")').first();
    if (await nextButton.isVisible()) {
      await nextButton.click();
      console.log('Clicked Next');
      await page.waitForTimeout(3000);
    }
    
    await page.screenshot({ path: '/tmp/x_login_2.png' });
    console.log('Screenshot saved: /tmp/x_login_2.png');
    
    // Look for password input
    const passwordInput = await page.locator('input[type="password"]').first();
    if (await passwordInput.isVisible()) {
      console.log('Found password input, typing...');
      await passwordInput.fill('BeginnerAI123@');
      await page.waitForTimeout(1000);
      
      // Click Log in
      const loginButton = await page.locator('button:has-text("Log in")').first();
      if (await loginButton.isVisible()) {
        await loginButton.click();
        console.log('Clicked Log in');
        await page.waitForTimeout(5000);
      }
    }
    
    await page.screenshot({ path: '/tmp/x_login_3.png' });
    console.log('Screenshot saved: /tmp/x_login_3.png');
    console.log('Current URL:', page.url());
  } else {
    console.log('Username input not found');
  }
  
} catch (err) {
  console.error('Error:', err.message);
  await page.screenshot({ path: '/tmp/x_error.png' });
}

// Save cookies for later use
const cookies = await context.cookies();
const fs = await import('fs');
fs.writeFileSync('/tmp/x_cookies.json', JSON.stringify(cookies, null, 2));
console.log('Cookies saved');

await browser.close();
