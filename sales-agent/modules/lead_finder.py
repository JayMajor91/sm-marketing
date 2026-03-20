#!/usr/bin/env python3
"""
Lead Finder Module
==================
Discovers businesses that are ripe for AI automation.
Uses Google search, Yellow Pages, Yelp scraping (all free).
"""

import json
import os
import random
import re
import sys
import time
import urllib.parse
from datetime import datetime

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


def get_headers():
    return {
        "User-Agent": random.choice(config.USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "DNT": "1",
        "Connection": "keep-alive",
    }


def search_google(query, num_results=10):
    """Search Google and extract business listings."""
    results = []
    encoded = urllib.parse.quote_plus(query)
    url = f"https://www.google.com/search?q={encoded}&num={num_results}"

    try:
        resp = requests.get(url, headers=get_headers(), timeout=config.REQUEST_TIMEOUT)
        soup = BeautifulSoup(resp.text, "html.parser")

        for div in soup.select("div.g"):
            title_el = div.select_one("h3")
            link_el = div.select_one("a[href]")
            snippet_el = div.select_one("div.VwiC3b, span.aCOpRe")

            if title_el and link_el:
                href = link_el.get("href", "")
                if href.startswith("/url?q="):
                    href = href.split("/url?q=")[1].split("&")[0]

                results.append({
                    "name": title_el.get_text(strip=True),
                    "url": urllib.parse.unquote(href),
                    "snippet": snippet_el.get_text(strip=True) if snippet_el else "",
                    "source": "google",
                })
    except Exception as e:
        print(f"  [!] Google search error: {e}")

    time.sleep(config.RATE_LIMIT_SECONDS + random.uniform(0.5, 2.0))
    return results


def search_yellowpages(industry, location):
    """Search YellowPages for businesses."""
    results = []
    search_term = urllib.parse.quote_plus(industry)
    geo = urllib.parse.quote_plus(location)
    url = f"https://www.yellowpages.com/search?search_terms={search_term}&geo_location_terms={geo}"

    try:
        resp = requests.get(url, headers=get_headers(), timeout=config.REQUEST_TIMEOUT)
        soup = BeautifulSoup(resp.text, "html.parser")

        for listing in soup.select("div.result"):
            name_el = listing.select_one("a.business-name")
            phone_el = listing.select_one("div.phones")
            addr_el = listing.select_one("div.adr")
            website_el = listing.select_one("a.track-visit-website")

            if name_el:
                results.append({
                    "name": name_el.get_text(strip=True),
                    "phone": phone_el.get_text(strip=True) if phone_el else "",
                    "address": addr_el.get_text(strip=True) if addr_el else "",
                    "url": website_el.get("href", "") if website_el else "",
                    "source": "yellowpages",
                    "location": location,
                    "industry": industry,
                })
    except Exception as e:
        print(f"  [!] YellowPages error: {e}")

    time.sleep(config.RATE_LIMIT_SECONDS + random.uniform(0.5, 2.0))
    return results


def search_yelp(industry, location):
    """Search Yelp for businesses."""
    results = []
    search_term = urllib.parse.quote_plus(industry)
    geo = urllib.parse.quote_plus(location)
    url = f"https://www.yelp.com/search?find_desc={search_term}&find_loc={geo}"

    try:
        resp = requests.get(url, headers=get_headers(), timeout=config.REQUEST_TIMEOUT)
        soup = BeautifulSoup(resp.text, "html.parser")

        for card in soup.select("[data-testid='serp-ia-card']"):
            name_el = card.select_one("a[href*='/biz/']")
            if name_el:
                biz_url = "https://www.yelp.com" + name_el.get("href", "")
                results.append({
                    "name": name_el.get_text(strip=True),
                    "url": biz_url,
                    "source": "yelp",
                    "location": location,
                    "industry": industry,
                })
    except Exception as e:
        print(f"  [!] Yelp error: {e}")

    time.sleep(config.RATE_LIMIT_SECONDS + random.uniform(0.5, 2.0))
    return results


def _guess_common_emails(domain):
    """Generate common business email patterns for a domain as fallback."""
    if not domain:
        return []
    # Skip free email providers and hosting platforms
    skip_domains = {
        "gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "aol.com",
        "godaddy.com", "squarespace.com", "wix.com", "weebly.com",
        "wordpress.com", "shopify.com", "webflow.io",
    }
    if domain.lower() in skip_domains:
        return []
    return [
        f"info@{domain}",
        f"contact@{domain}",
        f"hello@{domain}",
        f"admin@{domain}",
        f"office@{domain}",
        f"enquiries@{domain}",
        f"sales@{domain}",
    ]


def extract_contact_info(url):
    """Visit a business website and extract email, phone, and other contact info."""
    contact = {"emails": [], "phones": [], "social": {}}

    # Expanded list of common contact page paths
    pages_to_check = [
        url,
        url.rstrip("/") + "/contact",
        url.rstrip("/") + "/contact-us",
        url.rstrip("/") + "/contactus",
        url.rstrip("/") + "/about",
        url.rstrip("/") + "/about-us",
        url.rstrip("/") + "/get-in-touch",
        url.rstrip("/") + "/team",
        url.rstrip("/") + "/our-team",
        url.rstrip("/") + "/enquiry",
        url.rstrip("/") + "/connect",
        url.rstrip("/") + "/support",
    ]

    email_pattern = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')
    phone_pattern = re.compile(r'[\+]?[(]?[0-9]{1,4}[)]?[-\s\./0-9]{7,15}')

    # Also check for mailto: links and obfuscated emails
    mailto_pattern = re.compile(r'mailto:([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})')

    # Junk email filters (expanded)
    junk_indicators = [
        "example.com", "sentry", "wixpress", "wordpress", "squarespace",
        ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".css", ".js",
        "noreply", "no-reply", "noreply@", "mailer-daemon", "postmaster",
        "user@domain", "filler@", "test@test", "@example.",
        "protection@", "cdn-cgi", "cloudflare", "gravatar",
    ]

    found_email = False
    for page_url in pages_to_check:
        try:
            resp = requests.get(page_url, headers=get_headers(),
                                timeout=config.REQUEST_TIMEOUT, allow_redirects=True)
            if resp.status_code != 200:
                continue

            text = resp.text

            # Extract emails from mailto: links first (higher quality)
            mailto_emails = mailto_pattern.findall(text)
            for email in mailto_emails:
                email_lower = email.lower()
                if not any(x in email_lower for x in junk_indicators):
                    contact["emails"].append(email_lower)
                    found_email = True

            # Extract emails from page text
            emails = email_pattern.findall(text)
            for email in emails:
                email_lower = email.lower()
                if not any(x in email_lower for x in junk_indicators):
                    contact["emails"].append(email_lower)
                    found_email = True

            # Extract phones
            phones = phone_pattern.findall(text)
            for phone in phones:
                cleaned = re.sub(r'[^\d+]', '', phone)
                if 7 <= len(cleaned) <= 15:
                    contact["phones"].append(phone.strip())

            # Extract social links
            soup = BeautifulSoup(text, "html.parser")
            for a in soup.find_all("a", href=True):
                href = a["href"]
                if "linkedin.com/company" in href:
                    contact["social"]["linkedin"] = href
                elif "twitter.com/" in href or "x.com/" in href:
                    contact["social"]["twitter"] = href
                elif "facebook.com/" in href:
                    contact["social"]["facebook"] = href

            time.sleep(0.5)

            # If we found emails, no need to check more pages
            if found_email and len(contact["emails"]) >= 2:
                break

        except Exception:
            continue

    # Deduplicate
    contact["emails"] = list(set(contact["emails"]))[:3]
    contact["phones"] = list(set(contact["phones"]))[:2]

    # Fallback: if no emails found, try common patterns with MX verification
    if not contact["emails"] and url:
        try:
            from urllib.parse import urlparse
            domain = urlparse(url).netloc.replace("www.", "")
            if domain:
                guessed = _guess_common_emails(domain)
                # Only add the first 2 guesses — they'll be verified by email_verifier before sending
                contact["guessed_emails"] = guessed[:2]
        except Exception:
            pass

    return contact


def find_leads(industries=None, locations=None, max_per_combo=10):
    """
    Main lead finder function.
    Searches multiple sources for businesses in target industries/locations.
    Returns a list of enriched lead dicts.
    """
    industries = industries or config.TARGET_INDUSTRIES[:5]
    locations = locations or config.TARGET_LOCATIONS[:3]

    all_leads = []
    seen_domains = set()

    print(f"\n🔍 RYAN SERHANT: Lead Discovery Starting")
    print(f"   Industries: {len(industries)} | Locations: {len(locations)}")
    print(f"   Max per combo: {max_per_combo}")
    print("=" * 60)

    for industry in industries:
        for location in locations:
            print(f"\n📍 Searching: {industry} in {location}")

            # Multi-source search
            leads = []

            # Google Maps-style search
            query = f"{industry} {location}"
            google_results = search_google(query, num_results=max_per_combo)
            leads.extend(google_results)

            # YellowPages
            yp_results = search_yellowpages(industry, location)
            leads.extend(yp_results[:max_per_combo])

            print(f"   Found {len(leads)} raw leads")

            # Deduplicate and enrich
            for lead in leads:
                url = lead.get("url", "")
                if not url or not url.startswith("http"):
                    continue

                # Extract domain for dedup
                try:
                    domain = urllib.parse.urlparse(url).netloc.lower()
                    domain = domain.replace("www.", "")
                except Exception:
                    continue

                if domain in seen_domains or not domain:
                    continue
                seen_domains.add(domain)

                # Enrich with contact info
                print(f"   📧 Enriching: {lead.get('name', domain)[:40]}...")
                contact = extract_contact_info(url)

                # Use scraped emails, fall back to guessed emails
                all_emails = contact["emails"]
                if not all_emails and contact.get("guessed_emails"):
                    all_emails = contact["guessed_emails"]

                enriched_lead = {
                    "id": f"lead_{len(all_leads)+1}_{int(time.time())}",
                    "name": lead.get("name", ""),
                    "url": url,
                    "domain": domain,
                    "industry": industry,
                    "location": location,
                    "phone": lead.get("phone", "") or (contact["phones"][0] if contact["phones"] else ""),
                    "emails": all_emails,
                    "primary_email": all_emails[0] if all_emails else "",
                    "email_source": "scraped" if contact["emails"] else ("guessed" if contact.get("guessed_emails") else "none"),
                    "social": contact["social"],
                    "source": lead.get("source", "unknown"),
                    "snippet": lead.get("snippet", ""),
                    "discovered_at": datetime.now().isoformat(),
                    "status": "new",
                    "ai_score": 0,
                    "outreach_count": 0,
                    "last_outreach": None,
                    "response": None,
                }

                all_leads.append(enriched_lead)

                if len(all_leads) >= config.MAX_LEADS_PER_RUN:
                    print(f"\n✅ Reached max leads ({config.MAX_LEADS_PER_RUN}). Stopping discovery.")
                    return all_leads

    print(f"\n✅ Discovery complete: {len(all_leads)} enriched leads found")
    return all_leads


if __name__ == "__main__":
    leads = find_leads(
        industries=config.TARGET_INDUSTRIES[:2],
        locations=config.TARGET_LOCATIONS[:2],
        max_per_combo=5
    )
    print(f"\nTotal leads: {len(leads)}")
    for lead in leads[:5]:
        print(f"  - {lead['name']} | {lead['primary_email']} | {lead['industry']}")
