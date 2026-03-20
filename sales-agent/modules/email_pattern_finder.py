#!/usr/bin/env python3
"""
Email Pattern Finder — Enhanced Email Discovery
================================================
Multiple strategies to find emails for leads without them:

1. DEEP website scraping (more pages, social links, structured data)
2. Google Search scraping ("company name" + email)
3. MX-verified pattern generation (info@/contact@ for domains with MX)
   - Marked as source "pattern_mx_verified" so outreach engine can
     handle them appropriately (e.g., lower priority, extra verification)

This is the #1 bottleneck fix for Ryan Serhant's pipeline.
Only 14% of leads have emails; this targets the other 86%.
"""

import dns.resolver
import json
import os
import sys
import re
import time
import random
import hashlib
from datetime import datetime
from urllib.parse import urlparse, urljoin, quote_plus

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from modules.email_verifier import is_junk_email, check_syntax, check_mx_records

# Email regex
EMAIL_RE = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')

# Domains to skip in scraped emails
SKIP_DOMAINS_IN_EMAIL = {
    "example.com", "sentry.io", "wixpress.com", "wordpress.org",
    "schema.org", "w3.org", "googleapis.com", "jquery.com",
    "google.com", "facebook.com", "twitter.com", "linkedin.com",
    "youtube.com", "tiktok.com", "pinterest.com", "whatsapp.com",
    "apple.com", "microsoft.com", "amazon.com", "cloudflare.com",
    "github.com", "stackoverflow.com", "wikipedia.org",
    "godaddy.com", "squarespace.com", "wix.com", "weebly.com",
    "mailchimp.com", "hubspot.com", "salesforce.com",
    "googleusercontent.com", "gstatic.com", "cdnjs.com",
}

# Extended contact page paths
CONTACT_PATHS = [
    "/contact", "/contact-us", "/contactus",
    "/about", "/about-us", "/aboutus",
    "/team", "/our-team", "/staff",
    "/imprint", "/impressum", "/legal",
    "/kontakt", "/contacto", "/contato", "/nous-contacter",
    "/get-in-touch", "/reach-us", "/connect",
    "/info", "/support", "/help",
    "/footer", "/sitemap",
    # Business-specific pages
    "/locations", "/offices", "/branches",
    "/meet-the-team", "/leadership", "/management",
    "/customer-service", "/inquiry", "/enquiry",
]

# Google Search page paths
GOOGLE_SEARCH_PATHS = [
    'site:{domain} email',
    '"{company}" email contact',
    '"{company}" "@{domain}"',
]

SKIP_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.svg', '.css', '.js',
                   '.webp', '.ico', '.pdf', '.zip', '.mp4', '.woff', '.woff2'}

# Domains where pattern guessing doesn't make sense
GENERIC_DOMAINS = {
    "gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "aol.com",
    "icloud.com", "mail.com", "protonmail.com", "live.com", "msn.com",
    "facebook.com", "google.com", "amazon.com", "twitter.com",
    "wix.com", "squarespace.com", "wordpress.com", "weebly.com",
    "godaddy.com", "webflow.io", "shopify.com",
}

# MX cache
_mx_cache = {}
_dead_domains = set()


def _get_headers():
    agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    ]
    return {
        "User-Agent": random.choice(agents),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }


def _is_valid_business_email(email: str) -> bool:
    """Check if scraped email looks like a real business contact."""
    email = email.strip().lower()
    if not check_syntax(email):
        return False
    if is_junk_email(email):
        return False
    domain = email.split('@')[1]
    if domain in SKIP_DOMAINS_IN_EMAIL:
        return False
    if any(email.endswith(ext) for ext in SKIP_EXTENSIONS):
        return False
    return True


def _extract_emails_from_html(html: str, prefer_domain: str = None) -> list:
    """Extract valid business emails from HTML, preferring the target domain."""
    found = EMAIL_RE.findall(html)
    valid = []
    seen = set()
    for email in found:
        email = email.strip().lower()
        # Clean up common scraping artifacts
        email = email.lstrip('.')
        if email in seen:
            continue
        seen.add(email)
        if _is_valid_business_email(email):
            valid.append(email)
    
    if prefer_domain and valid:
        # Sort: domain-matching emails first
        domain_emails = [e for e in valid if prefer_domain in e.split('@')[1]]
        other_emails = [e for e in valid if prefer_domain not in e.split('@')[1]]
        return domain_emails + other_emails
    
    return valid


def _extract_structured_emails(soup: BeautifulSoup) -> list:
    """Extract emails from structured data (mailto links, schema.org, meta tags)."""
    emails = []
    
    # mailto: links
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if href.startswith("mailto:"):
            email = href.replace("mailto:", "").split("?")[0].strip().lower()
            if _is_valid_business_email(email):
                emails.append(email)
    
    # Schema.org email
    for script in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(script.string or "")
            if isinstance(data, dict):
                for key in ("email", "contactPoint", "author"):
                    val = data.get(key)
                    if isinstance(val, str) and "@" in val:
                        if _is_valid_business_email(val.lower()):
                            emails.append(val.lower())
                    elif isinstance(val, dict) and "email" in val:
                        e = val["email"]
                        if isinstance(e, str) and _is_valid_business_email(e.lower()):
                            emails.append(e.lower())
        except (json.JSONDecodeError, TypeError):
            pass
    
    # Meta tags
    for meta in soup.find_all("meta"):
        content = meta.get("content", "")
        if "@" in content:
            found = EMAIL_RE.findall(content)
            for email in found:
                if _is_valid_business_email(email.lower()):
                    emails.append(email.lower())
    
    return list(dict.fromkeys(emails))  # dedupe preserving order


def _domain_has_mx(domain: str) -> bool:
    """Check if domain has MX records. Cached."""
    if domain in _dead_domains:
        return False
    if domain in _mx_cache:
        return True
    result = check_mx_records(domain)
    if result["has_mx"]:
        _mx_cache[domain] = True
        return True
    _dead_domains.add(domain)
    return False


def extract_domain_from_url(url: str) -> str | None:
    """Extract business domain from a URL."""
    if not url:
        return None
    url = url.lower().strip()
    if not url.startswith("http"):
        url = "https://" + url
    try:
        parsed = urlparse(url)
        domain = parsed.hostname or ""
    except Exception:
        return None
    
    if not domain or '.' not in domain:
        return None
    
    # Remove www.
    if domain.startswith("www."):
        domain = domain[4:]
    
    if domain in GENERIC_DOMAINS:
        return None
    
    # Skip social/directory URLs
    social = ['facebook.com', 'instagram.com', 'linkedin.com', 'twitter.com',
              'yelp.com', 'yellowpages.com', 'bbb.org']
    if any(s in domain for s in social):
        return None
    
    return domain


# ─── Strategy 1: Enhanced Website Scraping ───────────────────────────────

def scrape_website_for_email(url: str, max_pages: int = 6, timeout: int = 6) -> list:
    """
    Deep scrape a website for emails. Checks homepage + contact/about pages.
    Also checks structured data (mailto, schema.org, meta).
    """
    if not url:
        return []
    if not url.startswith("http"):
        url = "https://" + url
    url = url.rstrip("/")
    
    domain = extract_domain_from_url(url) or ""
    all_emails = []
    pages_checked = 0
    
    headers = _get_headers()
    
    # Check homepage
    try:
        resp = requests.get(url, headers=headers, timeout=timeout, allow_redirects=True)
        if resp.status_code == 200:
            all_emails.extend(_extract_emails_from_html(resp.text, domain))
            soup = BeautifulSoup(resp.text, "html.parser")
            all_emails.extend(_extract_structured_emails(soup))
            pages_checked += 1
    except Exception:
        pass
    
    if all_emails:
        return list(dict.fromkeys(all_emails))
    
    # Check contact/about pages
    for path in CONTACT_PATHS:
        if pages_checked >= max_pages:
            break
        if all_emails:
            break
        
        page_url = url + path
        try:
            resp = requests.get(page_url, headers=headers, timeout=timeout, allow_redirects=True)
            if resp.status_code == 200 and len(resp.text) > 500:
                emails = _extract_emails_from_html(resp.text, domain)
                all_emails.extend(emails)
                soup = BeautifulSoup(resp.text, "html.parser")
                all_emails.extend(_extract_structured_emails(soup))
                pages_checked += 1
        except Exception:
            pass
        
        time.sleep(random.uniform(0.2, 0.5))
    
    return list(dict.fromkeys(all_emails))


# ─── Strategy 2: Google Search ───────────────────────────────────────────

def google_search_for_email(company_name: str, domain: str = None) -> list:
    """Search Google for the company's email address."""
    if not company_name:
        return []
    
    query = f'"{company_name}" email'
    if domain:
        query += f' "@{domain}"'
    
    encoded = quote_plus(query)
    url = f"https://www.google.com/search?q={encoded}&num=5"
    
    try:
        resp = requests.get(url, headers=_get_headers(), timeout=8)
        if resp.status_code == 200:
            emails = _extract_emails_from_html(resp.text, domain)
            return emails
    except Exception:
        pass
    
    return []


# ─── Strategy 3: MX-Verified Pattern ────────────────────────────────────

def generate_pattern_email(domain: str) -> str | None:
    """
    Generate info@domain if domain has MX records.
    This is a fallback — marked with special source so outreach
    engine knows it's a pattern-generated email.
    """
    if not domain or domain in GENERIC_DOMAINS:
        return None
    
    if not _domain_has_mx(domain):
        return None
    
    email = f"info@{domain}"
    if not is_junk_email(email) and check_syntax(email):
        return email
    
    email = f"contact@{domain}"
    if not is_junk_email(email) and check_syntax(email):
        return email
    
    return None


# ─── Main Enrichment Pipeline ────────────────────────────────────────────

def enrich_leads_with_patterns(leads_db_path: str = None, max_leads: int = 100,
                                save: bool = True) -> dict:
    """
    Batch-enrich leads using multiple strategies:
    1. Enhanced website scraping (homepage + contact pages + structured data)
    2. Google search for emails  
    3. MX-verified pattern generation (fallback)
    """
    leads_db_path = leads_db_path or config.LEADS_DB
    
    with open(leads_db_path) as f:
        leads = json.load(f)
    
    # Find leads with website/domain but no email
    candidates = []
    for lead in leads:
        if lead.get('email') or lead.get('primary_email'):
            continue
        if lead.get('status') in ('removed', 'converted', 'lost'):
            continue
        website = lead.get('website', '')
        if website:
            domain = extract_domain_from_url(website)
            if domain:
                candidates.append((lead, domain, website))
    
    print(f"\n🔍 EMAIL DISCOVERY: {len(candidates)} leads with websites but no email", flush=True)
    print(f"   Processing up to {max_leads} leads", flush=True)
    print(f"   Strategies: website scraping → Google search → MX pattern", flush=True)
    print("=" * 60, flush=True)
    
    stats = {
        "total_candidates": len(candidates),
        "processed": 0,
        "found_scrape": 0,
        "found_google": 0,
        "found_pattern": 0,
        "no_mx": 0,
        "not_found": 0,
        "errors": 0,
        "emails_found": [],
    }
    
    random.shuffle(candidates)
    batch = candidates[:max_leads]
    
    for i, (lead, domain, website) in enumerate(batch):
        name = lead.get('name', 'Unknown')
        print(f"\n  [{i+1}/{len(batch)}] {name[:45]}", flush=True)
        print(f"     🌐 {domain}", flush=True)
        
        found_email = None
        source = None
        
        try:
            # Hard timeout per lead to prevent hangs
            import signal
            import socket as _sock
            _old_sock_to = _sock.getdefaulttimeout()
            _sock.setdefaulttimeout(6)
            def _alarm(s, f): raise TimeoutError()
            old = signal.signal(signal.SIGALRM, _alarm)
            signal.alarm(15)  # 15s max per lead
            
            try:
                # Strategy 1: Enhanced website scraping
                emails = scrape_website_for_email(website, max_pages=3, timeout=4)
                if emails:
                    found_email = emails[0]
                    source = "website_scrape_enhanced"
                    stats["found_scrape"] += 1
                    print(f"     ✅ SCRAPED: {found_email}", flush=True)
                
                # Strategy 2: Google search (only if scraping failed)
                if not found_email:
                    emails = google_search_for_email(name, domain)
                    if emails:
                        found_email = emails[0]
                        source = "google_search"
                        stats["found_google"] += 1
                        print(f"     ✅ GOOGLE: {found_email}", flush=True)
                
                # Strategy 3: MX pattern (fallback)
                if not found_email:
                    pattern_email = generate_pattern_email(domain)
                    if pattern_email:
                        found_email = pattern_email
                        source = "pattern_mx_verified"
                        stats["found_pattern"] += 1
                        print(f"     📧 PATTERN: {found_email} (MX verified)", flush=True)
                    elif domain in _dead_domains:
                        stats["no_mx"] += 1
                        print(f"     ❌ No MX records", flush=True)
                    else:
                        stats["not_found"] += 1
                        print(f"     ❌ No email found", flush=True)
            
            except TimeoutError:
                # Scraping/Google timed out — still try MX pattern (instant)
                if not found_email:
                    pattern_email = generate_pattern_email(domain)
                    if pattern_email:
                        found_email = pattern_email
                        source = "pattern_mx_verified"
                        stats["found_pattern"] += 1
                        print(f"     📧 PATTERN (after timeout): {found_email}", flush=True)
                    else:
                        stats["not_found"] += 1
                        print(f"     ❌ Timed out + no MX", flush=True)
            finally:
                signal.alarm(0)
                signal.signal(signal.SIGALRM, old)
                _sock.setdefaulttimeout(_old_sock_to)
            
            # Apply found email
            if found_email:
                lead["email"] = found_email
                lead["primary_email"] = found_email
                lead["email_source"] = source
                lead["email_found_at"] = datetime.now().isoformat()
                stats["emails_found"].append({
                    "company": name, "email": found_email,
                    "domain": domain, "source": source,
                })
            
            stats["processed"] += 1
        
        except Exception as e:
            stats["errors"] += 1
            print(f"     ⚠️  Error: {str(e)[:60]}", flush=True)
        
        time.sleep(random.uniform(0.5, 1.0))
    
    # Save (atomic write)
    total_found = stats["found_scrape"] + stats["found_google"] + stats["found_pattern"]
    if save and total_found > 0:
        tmp_path = leads_db_path + ".tmp"
        try:
            with open(tmp_path, "w") as f:
                json.dump(leads, f, indent=2, default=str)
            os.replace(tmp_path, leads_db_path)
            print(f"\n💾 Saved {total_found} new emails to {leads_db_path}", flush=True)
        except Exception as e:
            print(f"\n⚠️  Failed to save: {e}", flush=True)
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
    
    # Summary
    print(f"\n{'=' * 60}", flush=True)
    print(f"📊 EMAIL DISCOVERY RESULTS:", flush=True)
    print(f"   Processed:     {stats['processed']}", flush=True)
    print(f"   ✅ Scraped:     {stats['found_scrape']}", flush=True)
    print(f"   ✅ Google:      {stats['found_google']}", flush=True)
    print(f"   📧 MX Pattern:  {stats['found_pattern']}", flush=True)
    print(f"   🚫 No MX:      {stats['no_mx']}", flush=True)
    print(f"   ❌ Not found:   {stats['not_found']}", flush=True)
    print(f"   ⚠️  Errors:     {stats['errors']}", flush=True)
    total = stats['found_scrape'] + stats['found_google'] + stats['found_pattern']
    if stats['processed'] > 0:
        print(f"   Hit rate:      {total}/{stats['processed']} ({total/stats['processed']*100:.0f}%)", flush=True)
    print(f"{'=' * 60}", flush=True)
    
    return stats


# ─── CLI ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Enhanced email discovery for leads")
    parser.add_argument("--max", type=int, default=50, help="Max leads to process")
    parser.add_argument("--no-save", action="store_true", help="Don't save results")
    parser.add_argument("--test-url", type=str, help="Test scrape a single URL")
    args = parser.parse_args()
    
    if args.test_url:
        emails = scrape_website_for_email(args.test_url)
        print(f"\nEmails found: {emails}")
    else:
        stats = enrich_leads_with_patterns(max_leads=args.max, save=not args.no_save)
