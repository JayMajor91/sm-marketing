#!/usr/bin/env python3
"""
Email Discoverer - Extract email addresses from business websites.
Scans homepage, contact pages, and about pages for mailto: links and email patterns.
"""

import re
import random
import requests
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup

import config


def get_headers():
    """Return randomized request headers."""
    return {
        "User-Agent": random.choice(config.USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "DNT": "1",
    }


def is_valid_email(email):
    """Validate email format and filter out junk."""
    if not email:
        return False
    
    email = email.lower().strip()
    
    # Basic format check
    if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
        return False
    
    # Filter out common junk emails
    junk_patterns = [
        'example.com', 'test.com', 'email.com', 'domain.com',
        'yourname@', 'info@example', 'user@', 'name@',
        'noreply@', 'no-reply@', 'donotreply@',
        '.png', '.jpg', '.gif', '.svg', '.css', '.js',
        'wixpress.com', 'sentry.io', 'cloudflare',
    ]
    
    for pattern in junk_patterns:
        if pattern in email:
            return False
    
    # Must have a reasonable domain
    domain = email.split('@')[1]
    if len(domain) < 4 or '.' not in domain:
        return False
    
    return True


def extract_emails_from_text(text):
    """Extract all email addresses from a block of text."""
    # Standard email regex
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(pattern, text)
    
    # Clean and validate
    valid_emails = []
    for email in emails:
        email = email.lower().strip().rstrip('.')
        if is_valid_email(email):
            valid_emails.append(email)
    
    return list(set(valid_emails))


def extract_emails_from_html(html):
    """Extract emails from HTML source - checks mailto: links and visible text."""
    emails = set()
    
    try:
        soup = BeautifulSoup(html, 'lxml')
        
        # Method 1: mailto: links (most reliable)
        for link in soup.find_all('a', href=True):
            href = link.get('href', '')
            if 'mailto:' in href:
                email = href.replace('mailto:', '').split('?')[0].strip()
                if is_valid_email(email):
                    emails.add(email.lower())
        
        # Method 2: Text content
        text = soup.get_text()
        text_emails = extract_emails_from_text(text)
        emails.update(text_emails)
        
        # Method 3: Check meta tags and structured data
        for meta in soup.find_all('meta'):
            content = meta.get('content', '')
            meta_emails = extract_emails_from_text(content)
            emails.update(meta_emails)
        
        # Method 4: Check script tags for JSON-LD (structured data)
        for script in soup.find_all('script', type='application/ld+json'):
            if script.string:
                script_emails = extract_emails_from_text(script.string)
                emails.update(script_emails)
        
        # Method 5: Check href attributes generally
        for tag in soup.find_all(True, href=True):
            href_emails = extract_emails_from_text(tag['href'])
            emails.update(href_emails)
        
    except Exception:
        # If HTML parsing fails, try raw text extraction
        emails.update(extract_emails_from_text(html))
    
    return list(emails)


def score_email(email, business_website=""):
    """
    Score an email address by likely relevance.
    Higher score = more likely to be a real business contact.
    """
    score = 50  # Base score
    local, domain = email.lower().split('@')
    
    # Prefer emails on the business's own domain
    if business_website:
        biz_domain = urlparse(business_website).netloc.replace('www.', '')
        if domain == biz_domain:
            score += 30
    
    # Prefer certain prefixes (likely business contacts)
    high_value = ['info', 'contact', 'hello', 'office', 'admin', 'team', 'sales']
    medium_value = ['support', 'help', 'service', 'booking', 'appointments']
    low_value = ['careers', 'jobs', 'hr', 'press', 'media', 'legal']
    
    for prefix in high_value:
        if local.startswith(prefix):
            score += 20
            break
    
    for prefix in medium_value:
        if local.startswith(prefix):
            score += 10
            break
    
    for prefix in low_value:
        if local.startswith(prefix):
            score -= 10
            break
    
    # Personal names are good (likely owner/manager)
    if re.match(r'^[a-z]+\.[a-z]+$', local) or re.match(r'^[a-z]{2,}$', local):
        score += 15
    
    # Gmail/Yahoo are less ideal for business but still valid
    if domain in ('gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com', 'aol.com'):
        score -= 5
    
    return score


def discover_email(website_url):
    """
    Discover email addresses from a business website.
    Returns the best email found, or empty string.
    """
    if not website_url:
        return ""
    
    # Normalize URL
    if not website_url.startswith('http'):
        website_url = 'https://' + website_url
    
    all_emails = []
    
    # Check multiple pages
    pages_to_check = config.EMAIL_PAGES_TO_CHECK
    
    for page in pages_to_check:
        try:
            url = urljoin(website_url.rstrip('/') + '/', page.lstrip('/'))
            resp = requests.get(
                url, 
                headers=get_headers(), 
                timeout=config.EMAIL_DISCOVERY_TIMEOUT,
                allow_redirects=True,
                verify=False  # Some small business sites have cert issues
            )
            
            if resp.status_code == 200:
                page_emails = extract_emails_from_html(resp.text)
                all_emails.extend(page_emails)
            
        except requests.RequestException:
            continue
        except Exception:
            continue
    
    if not all_emails:
        return ""
    
    # Score and return the best email
    unique_emails = list(set(all_emails))
    scored = [(email, score_email(email, website_url)) for email in unique_emails]
    scored.sort(key=lambda x: x[1], reverse=True)
    
    return scored[0][0]


# ─── Standalone Usage ────────────────────────────────────────────────────────

if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python email_discoverer.py <website_url>")
        print("Example: python email_discoverer.py https://example-dental.com")
        sys.exit(1)
    
    url = sys.argv[1]
    print(f"🔍 Scanning {url} for email addresses...")
    
    email = discover_email(url)
    if email:
        print(f"✅ Found: {email}")
    else:
        print("❌ No email found")
