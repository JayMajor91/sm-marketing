#!/usr/bin/env python3
"""
Lead Finder v2 — OpenStreetMap + Email Discovery
=================================================
Uses Overpass API (OpenStreetMap) for free, unlimited business discovery.
No API keys needed. No rate limiting. No IP blocking.

Then enriches leads with email discovery from their websites.
"""

import json
import os
import random
import re
import sys
import time
import hashlib
from datetime import datetime

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

OVERPASS_URLS = [
    "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
]
OVERPASS_URL = OVERPASS_URLS[0]  # Default to mail.ru mirror (most reliable)

# Map our industry names to OSM tags
INDUSTRY_OSM_TAGS = {
    "dental practices": [("amenity", "dentist")],
    "medical clinics": [("amenity", "clinic"), ("amenity", "doctors")],
    "law firms": [("office", "lawyer")],
    "insurance agencies": [("office", "insurance")],
    "real estate agencies": [("office", "estate_agent")],
    "accounting firms": [("office", "accountant")],
    "auto dealerships": [("shop", "car")],
    "financial advisors": [("office", "financial")],
    "marketing agencies": [("office", "advertising_agency")],
    "recruiting agencies": [("office", "employment_agency")],
    "home services companies": [("craft", "plumber"), ("craft", "electrician"), ("craft", "hvac")],
    "property management": [("office", "estate_agent")],
    "veterinary clinics": [("amenity", "veterinary")],
    "restaurants": [("amenity", "restaurant")],
    "gyms and fitness": [("leisure", "fitness_centre")],
    "logistics companies": [("office", "logistics"), ("office", "freight"), ("office", "courier")],  # Removed post_office — was pulling USPS locations
    "e-commerce stores": [("shop", "wholesale"), ("office", "company")],
    "SaaS startups": [("office", "it"), ("office", "company")],
}

# City bounding boxes (south, west, north, east)
CITY_BOUNDS = {
    # ─── UK Cities ───────────────────────────────────────
    "London, UK": (51.2868, -0.5104, 51.6919, 0.3340),
    "Manchester, UK": (53.3808, -2.3180, 53.5446, -2.1473),
    "Birmingham, UK": (52.3811, -1.9800, 52.5686, -1.7509),
    "Leeds, UK": (53.7199, -1.6520, 53.8676, -1.4380),
    "Bristol, UK": (51.3997, -2.7240, 51.5134, -2.5103),
    "Edinburgh, UK": (55.8861, -3.3269, 55.9910, -3.0760),
    "Glasgow, UK": (55.7963, -4.3934, 55.9120, -4.1481),
    "Liverpool, UK": (53.3389, -3.0190, 53.4750, -2.8101),
    "Sheffield, UK": (53.3206, -1.5450, 53.4416, -1.3560),
    "Cardiff, UK": (51.4421, -3.2590, 51.5177, -3.1010),
    # ─── US Secondary Markets — Southeast ────────────────
    "Savannah, GA": (31.9300, -81.1900, 32.1200, -81.0100),
    "Augusta, GA": (33.3800, -82.0800, 33.5500, -81.9000),
    "Athens, GA": (33.9100, -83.4400, 34.0100, -83.3200),
    "Charleston, SC": (32.7000, -80.0500, 32.8500, -79.8700),
    "Greenville, SC": (34.8100, -82.4500, 34.9000, -82.3300),
    "Charlotte, NC": (35.0800, -80.9500, 35.3200, -80.7300),
    "Raleigh, NC": (35.7100, -78.7800, 35.8600, -78.5500),
    "Asheville, NC": (35.5300, -82.6300, 35.6300, -82.4800),
    "Birmingham, AL": (33.4000, -86.9300, 33.6000, -86.7000),
    "Huntsville, AL": (34.6300, -86.6800, 34.8000, -86.5000),
    # ─── US Secondary Markets — Mountain / Plains ────────
    "Billings, MT": (45.7300, -108.6100, 45.8300, -108.4700),
    "Bozeman, MT": (45.6500, -111.0800, 45.7200, -110.9700),
    "Missoula, MT": (46.8300, -114.0900, 46.9200, -113.9500),
    "Boise, ID": (43.5400, -116.3000, 43.6800, -116.1300),
    "Sioux Falls, SD": (43.4800, -96.8200, 43.6100, -96.6600),
    "Fargo, ND": (46.8300, -96.8800, 46.9300, -96.7600),
    # ─── US Secondary Markets — Mid-South / Other ────────
    "Knoxville, TN": (35.8800, -84.0300, 36.0500, -83.8200),
    "Chattanooga, TN": (34.9800, -85.3800, 35.1000, -85.2000),
    "Lexington, KY": (37.9600, -84.5700, 38.0900, -84.4100),
    "Richmond, VA": (37.4800, -77.5700, 37.6100, -77.3800),
    "Roanoke, VA": (37.2300, -80.0200, 37.3100, -79.8900),
    "Tulsa, OK": (35.9800, -96.0500, 36.2500, -95.7900),
    "Little Rock, AR": (34.6600, -92.4000, 34.8100, -92.2000),
    "Des Moines, IA": (41.5200, -93.7100, 41.6500, -93.5200),
    "Burlington, VT": (44.4400, -73.2500, 44.5100, -73.1700),
    # ─── US Major Metros ──────────────────────────────────
    "Miami, FL": (25.5584, -80.4944, 25.9556, -80.1176),
    "Houston, TX": (29.5223, -95.7880, 30.1107, -95.0145),
    "Austin, TX": (30.0986, -97.9383, 30.5168, -97.5614),
    "Atlanta, GA": (33.6479, -84.5514, 33.8868, -84.2897),
    "Nashville, TN": (35.9686, -86.9726, 36.3726, -86.5156),
    "Denver, CO": (39.6143, -105.1100, 39.9142, -104.6003),
    "Phoenix, AZ": (33.2901, -112.3240, 33.7498, -111.7880),
    "San Diego, CA": (32.5343, -117.2812, 33.0580, -116.9200),
    "Portland, OR": (45.4321, -122.8370, 45.6536, -122.4720),
    "Seattle, WA": (47.4919, -122.4597, 47.7341, -122.2244),
    "Minneapolis, MN": (44.8900, -93.3292, 45.0513, -93.1936),
    "Tampa, FL": (27.8214, -82.5566, 28.1714, -82.2545),
    "Dallas, TX": (32.6171, -96.9990, 33.0237, -96.4637),
    "Chicago, IL": (41.6445, -87.9401, 42.0230, -87.5237),
    "Boston, MA": (42.2279, -71.1912, 42.3969, -70.9863),
    # ─── Canada ──────────────────────────────────────────
    "Toronto, Canada": (43.5810, -79.6393, 43.8554, -79.1169),
    "Vancouver, Canada": (49.1981, -123.2648, 49.3160, -123.0231),
    "Calgary, Canada": (50.8428, -114.2715, 51.2128, -113.8605),
    "Montreal, Canada": (45.4100, -73.7408, 45.7058, -73.4747),
    "Ottawa, Canada": (45.2547, -75.8578, 45.4938, -75.5018),
    # ─── Europe ──────────────────────────────────────────
    "Dublin, Ireland": (53.2987, -6.3870, 53.4114, -6.1148),
    "Amsterdam, Netherlands": (52.3219, 4.7702, 52.4311, 4.9885),
    "Berlin, Germany": (52.3382, 13.0884, 52.6755, 13.7612),
    "Munich, Germany": (48.0616, 11.3608, 48.2482, 11.7230),
    "Frankfurt, Germany": (50.0150, 8.4726, 50.2273, 8.8004),
    "Paris, France": (48.8156, 2.2242, 48.9022, 2.4699),
    "Lyon, France": (45.7078, 4.7726, 45.8078, 4.9227),
    "Zurich, Switzerland": (47.3203, 8.4483, 47.4308, 8.6255),
    "Geneva, Switzerland": (46.1610, 6.0775, 46.2560, 6.2171),
    "Stockholm, Sweden": (59.2332, 17.8200, 59.4173, 18.1869),
    "Copenhagen, Denmark": (55.6153, 12.4534, 55.7270, 12.6735),
    "Oslo, Norway": (59.8000, 10.5800, 59.9700, 10.8500),
    "Helsinki, Finland": (60.1339, 24.8268, 60.2527, 25.0261),
    "Vienna, Austria": (48.1181, 16.1827, 48.3227, 16.5776),
    "Brussels, Belgium": (50.7963, 4.3139, 50.9131, 4.4372),
    "Lisbon, Portugal": (38.6916, -9.2298, 38.7955, -9.0870),
    "Madrid, Spain": (40.3120, -3.8340, 40.5431, -3.5249),
    "Barcelona, Spain": (41.3200, 2.0525, 41.4680, 2.2280),
    "Milan, Italy": (45.4000, 9.0408, 45.5355, 9.2780),
    "Rome, Italy": (41.7958, 12.3726, 41.9918, 12.5926),
    "Warsaw, Poland": (52.0978, 20.8513, 52.3680, 21.2711),
    "Prague, Czech Republic": (50.0020, 14.2244, 50.1774, 14.7068),
    # ─── Australia & New Zealand ─────────────────────────
    "Sydney, Australia": (-33.9806, 150.9688, -33.7178, 151.3430),
    "Melbourne, Australia": (-37.9510, 144.7733, -37.6010, 145.1412),
    "Brisbane, Australia": (-27.6037, 152.8838, -27.2876, 153.2218),
    "Perth, Australia": (-32.1153, 115.7414, -31.7236, 116.0169),
    "Auckland, New Zealand": (-36.9880, 174.6590, -36.7997, 174.8898),
    # ─── Middle East & Africa ────────────────────────────
    "Dubai, UAE": (24.9929, 55.0728, 25.3585, 55.5506),
    "Abu Dhabi, UAE": (24.3540, 54.3373, 24.5670, 54.7537),
    "Riyadh, Saudi Arabia": (24.5320, 46.5500, 24.8480, 46.8730),
    "Tel Aviv, Israel": (32.0000, 34.7300, 32.1500, 34.8500),
    "Johannesburg, South Africa": (-26.3245, 27.9397, -26.0813, 28.1480),
    "Cape Town, South Africa": (-34.0500, 18.3500, -33.8500, 18.6500),
    "Nairobi, Kenya": (-1.3667, 36.6833, -1.1833, 36.9500),
    # ─── Asia-Pacific ────────────────────────────────────
    "Singapore, Singapore": (1.2494, 103.6179, 1.4784, 104.0120),
    "Hong Kong, China": (22.1534, 113.8354, 22.5618, 114.4415),
    "Tokyo, Japan": (35.5302, 139.5498, 35.8175, 139.9126),
    "Seoul, South Korea": (37.4134, 126.7340, 37.7015, 127.1833),
    "Bangalore, India": (12.8340, 77.4601, 13.1439, 77.7601),
    "Mumbai, India": (18.8928, 72.7758, 19.2715, 72.9866),
    "New Delhi, India": (28.4041, 76.8389, 28.8835, 77.3478),
    "Manila, Philippines": (14.3870, 120.8983, 14.7517, 121.0746),
    "Bangkok, Thailand": (13.6204, 100.3279, 13.9555, 100.7077),
    "Kuala Lumpur, Malaysia": (2.9945, 101.5532, 3.2400, 101.7786),
    "Jakarta, Indonesia": (-6.3706, 106.6872, -6.0895, 106.9726),
    # ─── Latin America ───────────────────────────────────
    "Mexico City, Mexico": (19.2040, -99.3635, 19.5927, -98.9602),
    "Sao Paulo, Brazil": (-23.7237, -46.8254, -23.3575, -46.3650),
    "Buenos Aires, Argentina": (-34.7054, -58.5314, -34.5272, -58.3356),
    "Bogota, Colombia": (4.5100, -74.2250, 4.8350, -73.9956),
    "Santiago, Chile": (-33.6100, -70.7950, -33.3560, -70.5100),
    "Lima, Peru": (-12.2200, -77.1867, -11.9570, -76.8737),
}


def build_overpass_query(industry, city, limit=50):
    """Build Overpass QL query for an industry in a city."""
    tags = INDUSTRY_OSM_TAGS.get(industry, [])
    if not tags:
        # Fallback: search by name
        return None

    bounds = CITY_BOUNDS.get(city)
    if not bounds:
        return None

    south, west, north, east = bounds
    bbox = f"{south},{west},{north},{east}"

    # Build query with all tag combinations
    node_queries = []
    for key, value in tags:
        node_queries.append(f'  node["{key}"="{value}"]({bbox});')
        node_queries.append(f'  way["{key}"="{value}"]({bbox});')

    query = f"""
[out:json][timeout:30];
(
{chr(10).join(node_queries)}
);
out body {limit};
"""
    return query


def discover_businesses(industry, city, limit=50):
    """Find businesses using OpenStreetMap Overpass API."""
    query = build_overpass_query(industry, city, limit)
    if not query:
        print(f"  [!] No OSM tags mapped for '{industry}' in '{city}'")
        return []

    try:
        data = None
        for api_url in OVERPASS_URLS:
            try:
                resp = requests.post(
                    api_url,
                    data={"data": query},
                    timeout=(10, 20),  # (connect, read)
                    headers={"User-Agent": "SMMarketing-LeadFinder/1.0"}
                )
                if resp.status_code == 200:
                    data = resp.json()
                    break
                else:
                    print(f"  [!] {api_url} returned {resp.status_code}, trying next mirror...")
            except requests.exceptions.Timeout:
                print(f"  [!] {api_url} timed out, trying next mirror...")
            except Exception as mirror_err:
                print(f"  [!] {api_url} error: {mirror_err}, trying next mirror...")

        if data is None:
            print(f"  [!] All Overpass mirrors failed for {industry} in {city}")
            return []
        elements = data.get("elements", [])
        print(f"  Found {len(elements)} businesses via OpenStreetMap")

        leads = []
        for el in elements:
            tags = el.get("tags", {})
            name = tags.get("name")
            if not name:
                continue

            # Build lead
            lead = {
                "id": hashlib.md5(f"{name}-{city}".encode()).hexdigest()[:12],
                "name": name,
                "industry": industry,
                "location": city,
                "phone": tags.get("phone", tags.get("contact:phone", "")),
                "website": tags.get("website", tags.get("contact:website", "")),
                "email": tags.get("email", tags.get("contact:email", "")),
                "address": tags.get("addr:full", ""),
                "street": tags.get("addr:street", ""),
                "city_tag": tags.get("addr:city", ""),
                "source": "openstreetmap",
                "osm_id": el.get("id"),
                "lat": el.get("lat", tags.get("lat")),
                "lon": el.get("lon", tags.get("lon")),
                "discovered_at": datetime.now().isoformat(),
                "status": "new",
                "outreach_count": 0,
            }

            # Build full address if parts exist
            if lead["street"] and not lead["address"]:
                housenumber = tags.get("addr:housenumber", "")
                lead["address"] = f"{housenumber} {lead['street']}".strip()

            leads.append(lead)

        return leads

    except Exception as e:
        print(f"  [!] Overpass error: {e}")
        return []


def extract_emails_from_website(url, timeout=10):
    """Scrape a website for email addresses."""
    emails = set()
    if not url:
        return list(emails)

    # Normalize URL
    if not url.startswith("http"):
        url = "https://" + url

    try:
        resp = requests.get(
            url,
            headers={
                "User-Agent": random.choice(config.USER_AGENTS),
                "Accept": "text/html,application/xhtml+xml",
            },
            timeout=(3, min(timeout, 8)),  # (connect_timeout, read_timeout)
            allow_redirects=True,
        )
        if resp.status_code != 200:
            return list(emails)

        # Find emails in page text
        text = resp.text
        found = re.findall(
            r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
            text
        )
        for email in found:
            email = email.lower().strip()
            # Filter out common non-business emails
            skip_patterns = [
                "example.com", "sentry.io", "wixpress.com", "wordpress.org",
                "schema.org", "w3.org", "googleapis.com", "jquery.com",
                ".png", ".jpg", ".gif", ".svg", ".css", ".js",
                # Placeholder/junk emails (multilingual)
                "domain.com", "email@email", "test@test", "your@", "my@",
                "yourcompany.com", "yourdomain.com", "company.com",
                "name@your", "user@", "benutzer@", "utilisateur@",
                "usuario@", "utente@", "gebruiker@",
                "@2x.webp", "noreply@", "no-reply@", "donotreply@",
            ]
            if not any(p in email for p in skip_patterns):
                emails.add(email)

        # Also check contact/about pages for emails (limit to 3 to avoid long hangs)
        # Skip if already found emails on homepage
        if not emails:
            for path in ["/contact", "/contact-us", "/about"]:
                try:
                    contact_url = url.rstrip("/") + path
                    resp2 = requests.get(
                        contact_url,
                        headers={"User-Agent": random.choice(config.USER_AGENTS)},
                        timeout=(3, 5),  # (connect, read)
                        allow_redirects=True,
                    )
                    if resp2.status_code == 200:
                        found2 = re.findall(
                            r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
                            resp2.text
                        )
                        for email in found2:
                            email = email.lower().strip()
                            if not any(p in email for p in skip_patterns):
                                emails.add(email)
                except:
                    pass

    except Exception as e:
        pass

    return list(emails)


def enrich_leads(leads, enrich_emails=True, max_enrich=30):
    """Enrich leads with email discovery from websites.
    max_enrich: cap how many leads we attempt website scraping on (to avoid timeouts).
    """
    import signal

    class _EnrichTimeout(Exception):
        pass

    def _enrich_handler(signum, frame):
        raise _EnrichTimeout("Enrichment timed out")

    print(f"\n🔎 Enriching {len(leads)} leads (max website scrapes: {max_enrich})...", flush=True)
    enriched = 0
    scrape_count = 0

    for i, lead in enumerate(leads):
        # Skip if already has email
        if lead.get("email") or lead.get("primary_email"):
            if lead.get("email") and not lead.get("primary_email"):
                lead["primary_email"] = lead["email"]
            enriched += 1
            continue

        # Try to find email from website
        website = lead.get("website", "")
        if website and enrich_emails:
            # Cap website scraping to avoid timeout on large batches
            if scrape_count >= max_enrich:
                # Save domain but do NOT guess emails — protects sender reputation
                domain = website.replace("https://", "").replace("http://", "").replace("www.", "").split("/")[0]
                if domain and "." in domain:
                    lead["domain"] = domain
                continue

            scrape_count += 1
            print(f"  [{i+1}/{len(leads)}] Checking {lead['name'][:40]}... ", end="", flush=True)
            try:
                # Set global socket timeout as safety net (resets after)
                import socket
                old_timeout = socket.getdefaulttimeout()
                socket.setdefaulttimeout(8)
                try:
                    old_handler = signal.signal(signal.SIGALRM, _enrich_handler)
                    signal.alarm(25)
                    emails = extract_emails_from_website(website, 5)
                    signal.alarm(0)
                    signal.signal(signal.SIGALRM, old_handler)
                except _EnrichTimeout:
                    signal.alarm(0)
                    signal.signal(signal.SIGALRM, old_handler)
                    emails = []
                    print(f"⏰ TIMEOUT", flush=True)
                finally:
                    socket.setdefaulttimeout(old_timeout)
            except Exception:
                emails = []

            if emails:
                # Filter junk emails before saving
                from modules.email_verifier import is_junk_email, check_syntax
                clean_emails = [e for e in emails if check_syntax(e) and not is_junk_email(e)]
                if clean_emails:
                    lead["primary_email"] = clean_emails[0]
                    lead["all_emails"] = clean_emails
                    lead["email"] = clean_emails[0]
                    enriched += 1
                    print(f"✅ {clean_emails[0]}", flush=True)
                else:
                    print(f"🗑️ All emails were junk: {emails}", flush=True)
            elif not any(c in (lead.get("_enrich_status", "")) for c in ["TIMEOUT"]):
                # No email found from website scraping — save domain but do NOT guess emails
                # Jay directive Feb 17: guessed emails (info@, contact@) destroy domain reputation
                domain = website.replace("https://", "").replace("http://", "").replace("www.", "").split("/")[0]
                if domain and "." in domain:
                    lead["domain"] = domain
                print(f"❌ No email found on website", flush=True)

            time.sleep(random.uniform(0.5, 1.5))  # Be polite

    print(f"\n📊 Enrichment: {enriched}/{len(leads)} leads have confirmed emails")
    return leads


def find_leads(industries=None, locations=None, max_per_combo=20):
    """
    Main discovery function. Finds businesses across industries and locations.
    """
    industries = industries or config.TARGET_INDUSTRIES[:3]
    locations = locations or config.TARGET_LOCATIONS[:3]

    print(f"\n🔍 RYAN SERHANT: Lead Discovery v2 (OpenStreetMap)")
    print(f"   Industries: {len(industries)} | Locations: {len(locations)}")
    print(f"   Max per combo: {max_per_combo}")
    print("=" * 60)

    all_leads = []

    for industry in industries:
        for location in locations:
            print(f"\n📍 Searching: {industry} in {location}")
            leads = discover_businesses(industry, location, limit=max_per_combo)

            # Accept all OSM results — they're already geo-bounded to the city
            # OSM Overpass queries use bounding boxes so results are location-accurate
            all_leads.extend(leads)
            print(f"  Kept {len(leads)} leads")

            time.sleep(1)  # Be polite to Overpass API

    # Enrich with emails — reduced scraping when pipeline is large to save time for outreach
    enrich_cap = 15 if len(all_leads) > 100 else 30
    all_leads = enrich_leads(all_leads, max_enrich=enrich_cap)

    print(f"\n✅ Discovery complete: {len(all_leads)} enriched leads found")
    return all_leads


# ─── CLI test ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    leads = find_leads(
        industries=["dental practices", "insurance agencies"],
        locations=["Miami, FL"],
        max_per_combo=15,
    )
    print(f"\n{'='*60}")
    print(f"RESULTS: {len(leads)} leads")
    print(f"{'='*60}")
    for lead in leads:
        print(f"  🏢 {lead['name']}")
        print(f"     📧 {lead.get('primary_email', lead.get('probable_email', 'N/A'))}")
        print(f"     📞 {lead.get('phone', 'N/A')}")
        print(f"     🌐 {lead.get('website', 'N/A')}")
        print()
