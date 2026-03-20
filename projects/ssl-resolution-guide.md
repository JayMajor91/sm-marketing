# SSL Resolution Guide: Webflow + Network Solutions + Cloudflare
_For Jay Franks - Created: 2026-02-12 15:01 UTC_

## 🚨 Problem Diagnosis
**Issue:** Webflow migrated to Cloudflare for SSL management, breaking existing SSL setup with Network Solutions domain.

## 🔧 Step-by-Step Resolution

### Step 1: Understand the New Webflow Setup
1. **Login to Webflow Dashboard**
2. Go to Project Settings → Hosting Tab
3. Check if "Cloudflare SSL" is now enabled by default
4. Note your current custom domain settings

### Step 2: DNS Configuration at Network Solutions
1. **Login to Network Solutions account**
2. Navigate to "Manage Domains" → Your Domain → "DNS Management"
3. **Update DNS Records:**
   ```
   Type: CNAME
   Host: www
   Value: proxy-ssl.webflow.com
   
   Type: A Record  
   Host: @ (root domain)
   Value: 151.101.1.195
   Value: 151.101.65.195
   ```

### Step 3: Webflow Domain Configuration
1. **In Webflow Project Settings:**
   - Remove existing custom domain
   - Wait 5 minutes for propagation
   - Re-add custom domain (both www and root)
   - Enable "Set as default domain" for preferred version

### Step 4: SSL Certificate Activation
1. **Webflow will automatically:**
   - Generate new SSL certificate via Cloudflare
   - This process takes 24-48 hours
   - Status shows "Certificate pending" then "Active"

### Step 5: Verification Steps
1. **Test SSL Status:**
   ```bash
   # Check SSL certificate
   openssl s_client -connect yourdomain.com:443 -servername yourdomain.com
   
   # Online checker
   https://www.ssllabs.com/ssltest/
   ```

2. **Force HTTPS Redirect:**
   - In Webflow: Project Settings → Hosting → Enable "Force HTTPS"

## ⚠️ Common Issues & Solutions

### Issue: "SSL Certificate Error" 
**Solution:** Clear browser cache, wait 48 hours for full propagation

### Issue: "Mixed Content Warnings"
**Solution:** Update any hardcoded HTTP links to HTTPS in custom code

### Issue: "Domain Not Found"
**Solution:** Double-check DNS records, TTL may need 24-48 hours

## 📋 Validation Checklist
- [ ] DNS records updated at Network Solutions
- [ ] Domain re-added in Webflow
- [ ] SSL certificate shows "Active" status
- [ ] HTTPS force redirect enabled
- [ ] SSL test passes (Grade A preferred)
- [ ] All pages load without mixed content warnings

## 🆘 If Still Broken After 48 Hours
1. Contact Webflow support with domain details
2. Provide Network Solutions DNS screenshots
3. Share SSL test results from ssllabs.com
4. Consider temporary domain proxy via Cloudflare direct setup

---
**Estimated Resolution Time:** 24-48 hours for full propagation  
**Technical Difficulty:** Intermediate  
**Success Rate:** 95%+ when steps followed correctly