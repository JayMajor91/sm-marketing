#!/usr/bin/env python3
"""
Business Scraper - Google Maps & Web Scraper for Lead Generation
Scrapes businesses by industry and location using free tools only.
"""

import argparse
import csv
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
from tqdm import tqdm
from colorama import init, Fore, Style

import config
from email_discoverer import discover_email

init(autoreset=True)

# ─── Helpers ───────────────────────────────────────────────────────────────────

def get_headers():
    """Return randomized request headers."""
    return {
        "User-Agent": random.choice(config.USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate",
        "DNT": "1",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
    }


def clean_text(text):
    """Clean extracted text."""
    if not text:
        return ""
    return re.sub(r'\s+', ' ', text).strip()


def extract_phone(text):
    """Extract phone number from text using regex."""
    patterns = [
        r'\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}',
        r'\+?1?[\s.-]?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}',
    ]
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(0).strip()
    return ""


def extract_website_from_text(text):
    """Extract URL from text."""
    match = re.search(r'https?://[^\s<>"\']+|www\.[^\s<>"\']+', text)
    if match:
        url = match.group(0).rstrip('.,;:)')
        if not url.startswith('http'):
            url = 'https://' + url
        return url
    return ""


def rate_limit():
    """Sleep with jitter to avoid detection."""
    delay = config.RATE_LIMIT_SECONDS + random.uniform(0.5, 1.5)
    time.sleep(delay)


# ─── Google Search Scraper ────────────────────────────────────────────────────

def scrape_google_search(query, location, max_results=50):
    """
    Scrape Google search results for businesses.
    Uses Google search with Maps-oriented queries.
    """
    businesses = []
    seen_names = set()
    
    search_queries = [
        f'{query} in {location}',
        f'{query} near {location} phone email',
        f'{query} {location} contact information',
        f'best {query} in {location}',
    ]
    
    print(f"\n{Fore.CYAN}🔍 Searching for: {query} in {location}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}   Target: {max_results} businesses{Style.RESET_ALL}\n")
    
    pbar = tqdm(total=max_results, desc="Scraping", bar_format='{l_bar}{bar}| {n_fmt}/{total_fmt}')
    
    for search_q in search_queries:
        if len(businesses) >= max_results:
            break
            
        start = 0
        while start < max_results and len(businesses) < max_results:
            try:
                encoded_q = urllib.parse.quote_plus(search_q)
                url = f"https://www.google.com/search?q={encoded_q}&start={start}&num=10"
                
                resp = requests.get(url, headers=get_headers(), timeout=config.REQUEST_TIMEOUT)
                
                if resp.status_code == 429:
                    print(f"\n{Fore.RED}⚠ Rate limited. Waiting 30s...{Style.RESET_ALL}")
                    time.sleep(30)
                    continue
                    
                if resp.status_code != 200:
                    break
                
                soup = BeautifulSoup(resp.text, 'lxml')
                results = soup.select('div.g, div[data-hveid]')
                
                if not results:
                    break
                
                for result in results:
                    if len(businesses) >= max_results:
                        break
                    
                    biz = parse_search_result(result, query, location)
                    if biz and biz['name'] not in seen_names:
                        seen_names.add(biz['name'])
                        businesses.append(biz)
                        pbar.update(1)
                
                start += 10
                rate_limit()
                
            except requests.RequestException as e:
                print(f"\n{Fore.RED}⚠ Request error: {e}{Style.RESET_ALL}")
                rate_limit()
                break
    
    pbar.close()
    return businesses


def parse_search_result(result, query, location):
    """Parse a single Google search result into a business dict."""
    try:
        # Extract title/business name
        title_el = result.select_one('h3')
        if not title_el:
            return None
        name = clean_text(title_el.get_text())
        
        # Skip irrelevant results
        skip_keywords = ['yelp.com', 'yellowpages', 'bbb.org', 'facebook.com', 
                        'linkedin.com', 'wikipedia', 'indeed.com', 'glassdoor']
        result_text = result.get_text().lower()
        if any(kw in result_text for kw in skip_keywords):
            # Still try to extract the actual business name from aggregator results
            pass
        
        # Extract URL
        link_el = result.select_one('a[href]')
        website = ""
        if link_el:
            href = link_el.get('href', '')
            if href.startswith('http') and 'google.com' not in href:
                website = href.split('&')[0]  # Clean tracking params
        
        # Extract snippet text for phone/details
        snippet_el = result.select_one('div.VwiC3b, span.st, div[data-sncf]')
        snippet = clean_text(snippet_el.get_text()) if snippet_el else ""
        
        # Extract phone from snippet
        phone = extract_phone(snippet) or extract_phone(result.get_text())
        
        # Get full text for address extraction
        full_text = result.get_text()
        
        # Extract address (look for patterns)
        address = extract_address(full_text, location)
        
        if not name or len(name) < 2:
            return None
        
        return {
            'name': name,
            'phone': phone,
            'website': website,
            'email': '',  # Will be filled by email discoverer
            'address': address,
            'industry': query,
            'location': location,
            'source': 'google_search',
            'scraped_at': datetime.now().isoformat(),
        }
        
    except Exception:
        return None


def extract_address(text, location):
    """Try to extract an address from text."""
    # Look for common address patterns
    patterns = [
        r'\d{1,5}\s+[\w\s]+(?:St|Street|Ave|Avenue|Blvd|Boulevard|Dr|Drive|Rd|Road|Ln|Lane|Way|Ct|Court|Pl|Place)[\w\s,]*\d{5}',
        r'\d{1,5}\s+[\w\s]+(?:St|Street|Ave|Avenue|Blvd|Boulevard|Dr|Drive|Rd|Road|Ln|Lane|Way|Ct|Court|Pl|Place)',
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return clean_text(match.group(0))
    return ""


# ─── Google Maps Scraper ──────────────────────────────────────────────────────

def scrape_google_maps(query, location, max_results=50):
    """
    Scrape Google Maps search results.
    Uses the Google Maps search URL to find businesses.
    """
    businesses = []
    seen_names = set()
    
    search_term = f"{query} in {location}"
    encoded = urllib.parse.quote_plus(search_term)
    
    print(f"\n{Fore.CYAN}🗺️  Searching Google Maps: {query} in {location}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}   Target: {max_results} businesses{Style.RESET_ALL}\n")
    
    # Google Maps search URL
    maps_url = f"https://www.google.com/maps/search/{encoded}/"
    
    try:
        resp = requests.get(maps_url, headers=get_headers(), timeout=config.REQUEST_TIMEOUT)
        
        if resp.status_code != 200:
            print(f"{Fore.YELLOW}⚠ Google Maps returned {resp.status_code}, falling back to search...{Style.RESET_ALL}")
            return scrape_google_search(query, location, max_results)
        
        # Google Maps embeds JSON data in the page
        # Try to extract business data from the page source
        text = resp.text
        
        # Look for business data patterns in the Maps response
        businesses = extract_maps_data(text, query, location)
        
        if not businesses:
            print(f"{Fore.YELLOW}⚠ No Maps data extracted, trying search method...{Style.RESET_ALL}")
            return scrape_google_search(query, location, max_results)
        
        print(f"{Fore.GREEN}✓ Found {len(businesses)} businesses from Maps{Style.RESET_ALL}")
        
    except requests.RequestException as e:
        print(f"{Fore.YELLOW}⚠ Maps request failed ({e}), falling back to search...{Style.RESET_ALL}")
        return scrape_google_search(query, location, max_results)
    
    # If we didn't get enough from Maps, supplement with search
    if len(businesses) < max_results:
        remaining = max_results - len(businesses)
        seen_names = {b['name'] for b in businesses}
        print(f"\n{Fore.CYAN}🔍 Supplementing with {remaining} more from Google Search...{Style.RESET_ALL}")
        search_results = scrape_google_search(query, location, remaining)
        for biz in search_results:
            if biz['name'] not in seen_names:
                businesses.append(biz)
                seen_names.add(biz['name'])
    
    return businesses[:max_results]


def extract_maps_data(html_text, query, location):
    """Extract business data from Google Maps HTML/JSON."""
    businesses = []
    
    # Google Maps embeds data in script tags as JSON-like structures
    # Look for patterns containing business info
    
    # Method 1: Extract from embedded JSON
    try:
        # Find JSON arrays in the page that contain business data
        # Google Maps uses a specific pattern: [null,null,null,["business name",...
        name_pattern = r'"([^"]{3,60})"[^"]*?"(\(\d+\.?\d*\)|\d+\.?\d*)"'
        
        # Look for structured business listings
        # Pattern: business name followed by rating, address, phone
        business_blocks = re.findall(
            r'\["([^"]{3,80})"\s*,\s*"([^"]*?)"\s*,\s*"([^"]*?)"',
            html_text
        )
        
        for block in business_blocks:
            name, field2, field3 = block
            if len(name) > 3 and not name.startswith('http'):
                phone = extract_phone(field2 + ' ' + field3)
                biz = {
                    'name': clean_text(name),
                    'phone': phone,
                    'website': '',
                    'email': '',
                    'address': '',
                    'industry': query,
                    'location': location,
                    'source': 'google_maps',
                    'scraped_at': datetime.now().isoformat(),
                }
                businesses.append(biz)
    except Exception:
        pass
    
    # Method 2: Look for specific Maps data patterns
    try:
        # Google Maps often includes phone numbers in format: "(\d{3}) \d{3}-\d{4}"
        phone_blocks = re.findall(
            r'"([^"]{5,60})","[^"]*","[^"]*","[^"]*","(\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4})"',
            html_text
        )
        seen = {b['name'] for b in businesses}
        for name, phone in phone_blocks:
            if name not in seen and len(name) > 3:
                businesses.append({
                    'name': clean_text(name),
                    'phone': phone,
                    'website': '',
                    'email': '',
                    'address': '',
                    'industry': query,
                    'location': location,
                    'source': 'google_maps',
                    'scraped_at': datetime.now().isoformat(),
                })
                seen.add(name)
    except Exception:
        pass
    
    # Method 3: Extract website URLs near business names
    try:
        url_blocks = re.findall(
            r'"(https?://(?!www\.google|maps\.google|play\.google)[a-zA-Z0-9][\w.-]+\.[a-z]{2,}[^"]*)"',
            html_text
        )
        # Try to associate URLs with businesses
        for i, biz in enumerate(businesses):
            if not biz['website'] and i < len(url_blocks):
                businesses[i]['website'] = url_blocks[i]
    except Exception:
        pass
    
    return businesses


# ─── Alternative: Yelp-style Scraper ─────────────────────────────────────────

def scrape_web_directories(query, location, max_results=50):
    """
    Scrape free business directories as a supplementary source.
    Uses DuckDuckGo search (less aggressive anti-scraping).
    """
    businesses = []
    seen_names = set()
    
    search_term = f"{query} {location} phone email contact"
    encoded = urllib.parse.quote_plus(search_term)
    
    print(f"\n{Fore.CYAN}🦆 Searching DuckDuckGo: {query} in {location}{Style.RESET_ALL}")
    
    try:
        url = f"https://html.duckduckgo.com/html/?q={encoded}"
        resp = requests.get(url, headers=get_headers(), timeout=config.REQUEST_TIMEOUT)
        
        if resp.status_code != 200:
            return businesses
        
        soup = BeautifulSoup(resp.text, 'lxml')
        results = soup.select('.result')
        
        pbar = tqdm(total=min(len(results), max_results), desc="Parsing DDG", 
                    bar_format='{l_bar}{bar}| {n_fmt}/{total_fmt}')
        
        for result in results[:max_results]:
            title_el = result.select_one('.result__title a, .result__a')
            snippet_el = result.select_one('.result__snippet')
            
            if not title_el:
                continue
            
            name = clean_text(title_el.get_text())
            snippet = clean_text(snippet_el.get_text()) if snippet_el else ""
            
            # Get link
            link = title_el.get('href', '')
            if 'uddg=' in link:
                # DuckDuckGo redirect URL
                link = urllib.parse.unquote(link.split('uddg=')[1].split('&')[0])
            
            phone = extract_phone(snippet)
            
            if name and name not in seen_names and len(name) > 2:
                seen_names.add(name)
                businesses.append({
                    'name': name,
                    'phone': phone,
                    'website': link if link.startswith('http') else '',
                    'email': '',
                    'address': extract_address(snippet, location),
                    'industry': query,
                    'location': location,
                    'source': 'duckduckgo',
                    'scraped_at': datetime.now().isoformat(),
                })
                pbar.update(1)
        
        pbar.close()
        
    except requests.RequestException as e:
        print(f"{Fore.RED}⚠ DuckDuckGo error: {e}{Style.RESET_ALL}")
    
    return businesses


# ─── Email Discovery Integration ─────────────────────────────────────────────

def enrich_with_emails(businesses):
    """Visit business websites to find email addresses."""
    print(f"\n{Fore.CYAN}📧 Discovering emails from {len(businesses)} business websites...{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}   This may take a while (checking contact pages)...{Style.RESET_ALL}\n")
    
    found_count = 0
    pbar = tqdm(businesses, desc="Finding emails", bar_format='{l_bar}{bar}| {n_fmt}/{total_fmt}')
    
    for biz in pbar:
        if biz.get('email'):
            found_count += 1
            continue
            
        if biz.get('website'):
            email = discover_email(biz['website'])
            if email:
                biz['email'] = email
                found_count += 1
                pbar.set_postfix({'found': found_count})
        
        time.sleep(random.uniform(1, 2))  # Be nice to servers
    
    pbar.close()
    print(f"\n{Fore.GREEN}✓ Found {found_count} email addresses{Style.RESET_ALL}")
    return businesses


# ─── CSV Export ───────────────────────────────────────────────────────────────

def export_csv(businesses, query, location):
    """Export businesses to CSV file."""
    os.makedirs(config.OUTPUT_DIR, exist_ok=True)
    
    # Create filename from query and location
    safe_query = re.sub(r'[^\w]', '_', query.lower()).strip('_')
    safe_location = re.sub(r'[^\w]', '_', location.lower()).strip('_')
    filename = f"{safe_query}_{safe_location}.csv"
    filepath = os.path.join(config.OUTPUT_DIR, filename)
    
    fieldnames = ['name', 'email', 'phone', 'website', 'address', 
                  'industry', 'location', 'source', 'scraped_at']
    
    with open(filepath, 'w', newline='', encoding=config.CSV_ENCODING) as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for biz in businesses:
            row = {k: biz.get(k, '') for k in fieldnames}
            writer.writerow(row)
    
    print(f"\n{Fore.GREEN}📊 Exported {len(businesses)} businesses to: {filepath}{Style.RESET_ALL}")
    
    # Print summary stats
    with_email = sum(1 for b in businesses if b.get('email'))
    with_phone = sum(1 for b in businesses if b.get('phone'))
    with_website = sum(1 for b in businesses if b.get('website'))
    
    print(f"\n{Fore.WHITE}   Summary:{Style.RESET_ALL}")
    print(f"   ├── Total businesses: {len(businesses)}")
    print(f"   ├── With email:       {with_email} ({with_email*100//max(len(businesses),1)}%)")
    print(f"   ├── With phone:       {with_phone} ({with_phone*100//max(len(businesses),1)}%)")
    print(f"   └── With website:     {with_website} ({with_website*100//max(len(businesses),1)}%)")
    
    return filepath


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="🏢 Business Scraper - Find leads for outbound email marketing",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scraper.py --query "dentists" --location "Austin, TX"
  python scraper.py --query "restaurants" --location "Miami, FL" --max-results 100
  python scraper.py --query "plumbers" --location "Denver, CO" --find-emails
  python scraper.py --query "lawyers" --location "New York, NY" --method all
        """
    )
    
    parser.add_argument('--query', '-q', required=True, help='Business type/industry to search')
    parser.add_argument('--location', '-l', required=True, help='City/location to search in')
    parser.add_argument('--max-results', '-n', type=int, default=config.MAX_RESULTS_DEFAULT,
                       help=f'Maximum results to scrape (default: {config.MAX_RESULTS_DEFAULT})')
    parser.add_argument('--find-emails', '-e', action='store_true',
                       help='Visit business websites to discover email addresses')
    parser.add_argument('--method', '-m', choices=['maps', 'search', 'ddg', 'all'], 
                       default='all', help='Scraping method (default: all)')
    parser.add_argument('--output', '-o', help='Custom output filename')
    
    args = parser.parse_args()
    
    print(f"\n{Fore.WHITE}{Style.BRIGHT}{'='*60}")
    print(f"  🏢 Business Scraper - Lead Generation Tool")
    print(f"{'='*60}{Style.RESET_ALL}")
    
    all_businesses = []
    seen_names = set()
    
    # Run selected scraping methods
    if args.method in ('maps', 'all'):
        results = scrape_google_maps(args.query, args.location, args.max_results)
        for biz in results:
            if biz['name'] not in seen_names:
                all_businesses.append(biz)
                seen_names.add(biz['name'])
    
    if args.method in ('search', 'all') and len(all_businesses) < args.max_results:
        remaining = args.max_results - len(all_businesses)
        results = scrape_google_search(args.query, args.location, remaining)
        for biz in results:
            if biz['name'] not in seen_names:
                all_businesses.append(biz)
                seen_names.add(biz['name'])
    
    if args.method in ('ddg', 'all') and len(all_businesses) < args.max_results:
        remaining = args.max_results - len(all_businesses)
        results = scrape_web_directories(args.query, args.location, remaining)
        for biz in results:
            if biz['name'] not in seen_names:
                all_businesses.append(biz)
                seen_names.add(biz['name'])
    
    if not all_businesses:
        print(f"\n{Fore.RED}❌ No businesses found. Try different search terms or location.{Style.RESET_ALL}")
        sys.exit(1)
    
    # Trim to max results
    all_businesses = all_businesses[:args.max_results]
    
    # Email discovery
    if args.find_emails:
        all_businesses = enrich_with_emails(all_businesses)
    
    # Export to CSV
    filepath = export_csv(all_businesses, args.query, args.location)
    
    print(f"\n{Fore.GREEN}{Style.BRIGHT}✅ Done! Run email generator next:{Style.RESET_ALL}")
    print(f"   python email_generator.py --input {filepath}")
    print()


if __name__ == '__main__':
    main()
