#!/usr/bin/env python3
"""
Email Re-Enrichment Module — Ryan Serhant Sales Agent
=====================================================
Re-scrapes websites of existing leads that have a URL but no email.
Focuses on /contact, /about, /team, /imprint, /impressum pages.

Also tries business directories and search engines when available.

Zero cost, no API key required.
"""

import re
import time
import random
import signal
import json
import os
import sys
import urllib.parse

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from modules.email_verifier import is_junk_email, check_syntax


# Email regex pattern
EMAIL_REGEX = re.compile(
    r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
)

# Patterns to skip in scraped emails
SKIP_IN_EMAIL = [
    "example.com", "sentry.io", "wixpress.com", "wordpress.org",
    "schema.org", "w3.org", "googleapis.com", "jquery.com",
    "google.com", "facebook.com", "twitter.com", "linkedin.com",
    "youtube.com", "tiktok.com", "pinterest.com", "whatsapp.com",
    "apple.com", "microsoft.com", "amazon.com", "cloudflare.com",
    "github.com", "stackoverflow.com", "wikipedia.org",
    "godaddy.com", "squarespace.com", "wix.com", "weebly.com",
    "mailchimp.com", "hubspot.com", "salesforce.com",
    "googleusercontent.com", "gstatic.com", "cdnjs.com",
    ".png", ".jpg", ".jpeg", ".gif", ".svg", ".css", ".js",
    ".webp", ".ico", ".pdf", ".zip", ".mp4", ".mp3", ".woff",
    "@2x",
]

# Contact page paths to try (in order of likelihood)
CONTACT_PATHS = [
    "/contact",
    "/contact-us",
    "/about",
    "/about-us",
    "/team",
    "/imprint",
    "/impressum",
    "/kontakt",     # German
    "/contacto",    # Spanish
    "/contato",     # Portuguese
    "/nous-contacter",  # French
    "/get-in-touch",
    "/reach-us",
    "/connect",
    "/info",
    "/support",
]


def _is_valid_business_email(email: str) -> bool:
    """Check if an email looks like a real business email."""
    email = email.strip().lower()
    if not check_syntax(email):
        return False
    if is_junk_email(email):
        return False
    if any(skip in email for skip in SKIP_IN_EMAIL):
        return False
    return True


def _extract_emails_from_html(html: str) -> list:
    """Extract valid business emails from HTML content."""
    found = EMAIL_REGEX.findall(html)
    valid = []
    seen = set()
    for email in found:
        email = email.strip().lower()
        if email in seen:
            continue
        seen.add(email)
        if _is_valid_business_email(email):
            valid.append(email)
    return valid


class _ScrapeTimeout(Exception):
    pass


def _timeout_handler(signum, frame):
    raise _ScrapeTimeout("Scrape timed out")


def deep_scrape_website(url: str, timeout_per_page: int = 8,
                        max_pages: int = 5, total_timeout: int = 30) -> list:
    """
    Deep scrape a website for email addresses.
    Checks the homepage + multiple contact/about page variants.
    
    Returns list of unique valid business emails found.
    """
    if not url:
        return []

    # Normalize URL
    if not url.startswith("http"):
        url = "https://" + url
    url = url.rstrip("/")

    all_emails = []
    pages_checked = 0
    
    # Set hard timeout for entire scrape
    old_handler = signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(total_timeout)

    headers = {
        "User-Agent": random.choice(config.USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml",
        "Accept-Language": "en-US,en;q=0.9",
    }

    try:
        # 1. Check homepage first
        try:
            resp = requests.get(url, headers=headers, timeout=min(timeout_per_page, 6),
                              allow_redirects=True)
            if resp.status_code == 200:
                emails = _extract_emails_from_html(resp.text)
                all_emails.extend(emails)
                pages_checked += 1
                
                # Also look for mailto: links which might have obfuscated emails
                soup = BeautifulSoup(resp.text, "html.parser")
                for a in soup.find_all("a", href=True):
                    href = a["href"]
                    if href.startswith("mailto:"):
                        email = href.replace("mailto:", "").split("?")[0].strip().lower()
                        if _is_valid_business_email(email):
                            all_emails.append(email)
        except:
            pass

        # 2. Check contact/about pages
        if pages_checked < max_pages:
            for path in CONTACT_PATHS:
                if pages_checked >= max_pages:
                    break
                if all_emails:
                    break  # Already found emails, no need to keep searching

                page_url = url + path
                try:
                    resp = requests.get(page_url, headers=headers,
                                      timeout=min(timeout_per_page, 6), allow_redirects=True)
                    if resp.status_code == 200:
                        emails = _extract_emails_from_html(resp.text)
                        all_emails.extend(emails)
                        
                        # Check mailto: links
                        soup = BeautifulSoup(resp.text, "html.parser")
                        for a in soup.find_all("a", href=True):
                            href = a["href"]
                            if href.startswith("mailto:"):
                                email = href.replace("mailto:", "").split("?")[0].strip().lower()
                                if _is_valid_business_email(email):
                                    all_emails.append(email)
                        
                        pages_checked += 1
                except:
                    pass
                
                time.sleep(random.uniform(0.3, 0.8))  # Be polite

    except _ScrapeTimeout:
        pass
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)

    # Deduplicate
    unique = list(dict.fromkeys(all_emails))
    return unique


def reenrich_leads(leads_db_path: str = None, max_leads: int = 50,
                   delay_range: tuple = (1, 3), save: bool = True) -> dict:
    """
    Re-enrich existing leads that have websites but no email.
    Deep scrapes their websites for contact information.
    
    Args:
        leads_db_path: Path to leads.json (default: config.LEADS_DB)
        max_leads: Maximum number of leads to process in one batch
        delay_range: (min, max) seconds between website scrapes
        save: Whether to save updated leads back to file
    
    Returns: stats dict
    """
    leads_db_path = leads_db_path or config.LEADS_DB
    
    with open(leads_db_path) as f:
        leads = json.load(f)

    # Find leads with website but no email
    candidates = [
        l for l in leads
        if l.get("website") and not l.get("primary_email")
        and l.get("status") not in ("removed", "converted", "lost")
    ]

    print(f"\n🔍 EMAIL RE-ENRICHMENT: {len(candidates)} leads have websites but no email")
    print(f"   Processing up to {max_leads} leads this batch")
    print("=" * 60)

    stats = {
        "total_candidates": len(candidates),
        "processed": 0,
        "found": 0,
        "not_found": 0,
        "errors": 0,
        "emails_found": [],
    }

    # Shuffle to avoid always processing the same leads
    random.shuffle(candidates)
    batch = candidates[:max_leads]

    for i, lead in enumerate(batch):
        website = lead.get("website", "")
        name = lead.get("name", "Unknown")

        print(f"\n  [{i+1}/{len(batch)}] {name[:45]}")
        print(f"     🌐 {website[:60]}")

        try:
            import socket as _sock
            _old_sock_timeout = _sock.getdefaulttimeout()
            _sock.setdefaulttimeout(8)
            try:
                emails = deep_scrape_website(website)
            finally:
                _sock.setdefaulttimeout(_old_sock_timeout)
            stats["processed"] += 1

            if emails:
                # Pick best email (prefer one matching website domain)
                domain = website.replace("https://", "").replace("http://", "").replace("www.", "").split("/")[0]
                domain_emails = [e for e in emails if domain and domain in e.split("@")[-1]]
                best = domain_emails[0] if domain_emails else emails[0]

                lead["primary_email"] = best
                lead["email"] = best
                lead["all_emails"] = emails
                lead["email_source"] = "re-enrichment"
                stats["found"] += 1
                stats["emails_found"].append({"company": name, "email": best})
                print(f"     ✅ Found: {best}")
            else:
                stats["not_found"] += 1
                print(f"     ❌ No email found")

        except Exception as e:
            stats["errors"] += 1
            print(f"     ⚠️ Error: {str(e)[:50]}")

        # Delay between scrapes
        time.sleep(random.uniform(*delay_range))

    # Save updated leads (atomic write to prevent data loss on kill)
    if save and stats["found"] > 0:
        import tempfile
        tmp_path = leads_db_path + ".tmp"
        try:
            with open(tmp_path, "w") as f:
                json.dump(leads, f, indent=2, default=str)
            # Atomic rename — either fully succeeds or file stays unchanged
            os.replace(tmp_path, leads_db_path)
            print(f"\n💾 Saved {stats['found']} new emails to {leads_db_path}")
        except Exception as e:
            print(f"\n⚠️ Failed to save: {e}")
            # Clean up temp file if it exists
            if os.path.exists(tmp_path):
                os.remove(tmp_path)

    print(f"\n{'=' * 60}")
    print(f"📊 RE-ENRICHMENT RESULTS:")
    print(f"   Candidates: {stats['total_candidates']}")
    print(f"   Processed: {stats['processed']}")
    print(f"   Found: {stats['found']}")
    print(f"   Not found: {stats['not_found']}")
    print(f"   Errors: {stats['errors']}")
    if stats['processed'] > 0:
        print(f"   Hit rate: {stats['found'] / stats['processed'] * 100:.1f}%")
    print(f"{'=' * 60}")

    return stats


# ─── CLI ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Re-enrich leads with email discovery")
    parser.add_argument("--max", type=int, default=50, help="Max leads to process")
    parser.add_argument("--no-save", action="store_true", help="Don't save results")
    parser.add_argument("--test-url", type=str, help="Test scrape a single URL")
    args = parser.parse_args()

    if args.test_url:
        emails = deep_scrape_website(args.test_url)
        print(f"\nEmails found: {emails}")
    else:
        stats = reenrich_leads(max_leads=args.max, save=not args.no_save)
