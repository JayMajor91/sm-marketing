#!/usr/bin/env python3
"""
Email Template Generator - Create personalized outreach emails from scraped business data.
Supports template-based and AI-powered (Ollama) generation.
"""

import argparse
import csv
import json
import os
import re
import sys
from datetime import datetime

import requests
from colorama import init, Fore, Style

import config

init(autoreset=True)

# ─── Template Engine ──────────────────────────────────────────────────────────

TEMPLATES = {
    'cold-outreach': 'templates/cold_outreach.txt',
    'follow-up': 'templates/follow_up.txt',
    'value-prop': 'templates/value_prop.txt',
}


def load_template(template_name):
    """Load an email template from file."""
    if template_name in TEMPLATES:
        filepath = TEMPLATES[template_name]
    else:
        filepath = template_name  # Allow custom file path
    
    # Check relative to script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(script_dir, filepath)
    
    if not os.path.exists(full_path):
        print(f"{Fore.RED}❌ Template not found: {full_path}{Style.RESET_ALL}")
        print(f"Available templates: {', '.join(TEMPLATES.keys())}")
        sys.exit(1)
    
    with open(full_path, 'r') as f:
        return f.read()


def generate_contact_name(business_name):
    """Generate a reasonable contact name/greeting when we don't have the actual name."""
    # Common patterns: remove suffixes like LLC, Inc, etc.
    cleaned = re.sub(r'\b(LLC|Inc|Corp|Ltd|Co|Group|Associates|Partners|Dental|Dentistry|Law|Legal|Medical|Clinic|Studio|Shop|Store|Center|Centre|Services|Solutions|Agency|Practice|Office|Orthodontics|Care)\b\.?', '', business_name, flags=re.IGNORECASE)
    # Remove location-sounding words
    cleaned = re.sub(r'\b(North|South|East|West|Downtown|Central|Metro|City|County|Austin|Dallas|Houston|Miami|Denver|Portland|Seattle|Chicago|Boston|Atlanta)\b', '', cleaned, flags=re.IGNORECASE)
    cleaned = cleaned.strip(' ,-')
    
    # If what's left looks like a person's name (2-3 words, all alpha), use it
    words = [w for w in cleaned.split() if w.isalpha() and len(w) > 1]
    if 2 <= len(words) <= 3 and all(w[0].isupper() for w in words):
        return words[0]  # Use first name
    
    # Otherwise use a generic greeting
    return "there"


def fill_template(template_text, business, user_config):
    """Fill template placeholders with business and user data."""
    contact_name = generate_contact_name(business.get('name', ''))
    
    replacements = {
        '{business_name}': business.get('name', 'your business'),
        '{contact_name}': contact_name,
        '{industry}': business.get('industry', 'your industry'),
        '{location}': business.get('location', 'your area'),
        '{phone}': business.get('phone', ''),
        '{website}': business.get('website', ''),
        '{email}': business.get('email', ''),
        '{your_name}': user_config.get('your_name', config.YOUR_NAME),
        '{your_company}': user_config.get('your_company', config.YOUR_COMPANY),
        '{your_email}': user_config.get('your_email', config.YOUR_EMAIL),
        '{meeting_link}': user_config.get('meeting_link', config.MEETING_LINK),
    }
    
    result = template_text
    for placeholder, value in replacements.items():
        result = result.replace(placeholder, value)
    
    return result


# ─── AI Email Generation (Ollama - Free Local LLM) ───────────────────────────

def check_ollama():
    """Check if Ollama is running and accessible."""
    try:
        resp = requests.get(f"{config.OLLAMA_BASE_URL}/api/tags", timeout=5)
        if resp.status_code == 200:
            models = resp.json().get('models', [])
            model_names = [m['name'] for m in models]
            return True, model_names
        return False, []
    except requests.RequestException:
        return False, []


def generate_ai_email(business, user_config, style="professional"):
    """Generate a personalized email using Ollama (free local LLM)."""
    
    prompt = f"""Write a short, personalized cold outreach email for a business.

Business Details:
- Name: {business.get('name', 'Unknown')}
- Industry: {business.get('industry', 'Unknown')}
- Location: {business.get('location', 'Unknown')}
- Website: {business.get('website', 'N/A')}

Sender Details:
- Name: {user_config.get('your_name', 'Jay')}
- Company: {user_config.get('your_company', 'Our Company')}
- Meeting Link: {user_config.get('meeting_link', 'https://calendly.com/meeting')}

Requirements:
- Style: {style}, friendly, concise
- Include a clear value proposition placeholder
- Include the meeting link naturally
- Keep it under 150 words
- Include subject line
- End with a P.S. line
- Make it feel personal, not mass-sent
- Do NOT use brackets or placeholder text — write a complete email

Write only the email, starting with "Subject:" line."""

    try:
        resp = requests.post(
            f"{config.OLLAMA_BASE_URL}/api/generate",
            json={
                "model": config.OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9,
                }
            },
            timeout=60
        )
        
        if resp.status_code == 200:
            return resp.json().get('response', '').strip()
        else:
            return None
            
    except requests.RequestException:
        return None


# ─── CSV Processing ──────────────────────────────────────────────────────────

def read_business_csv(filepath):
    """Read businesses from CSV file."""
    businesses = []
    
    with open(filepath, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            businesses.append(dict(row))
    
    return businesses


def export_emails_csv(businesses_with_emails, output_path):
    """Export businesses with generated email templates to CSV."""
    
    fieldnames = ['name', 'email', 'phone', 'website', 'address', 
                  'industry', 'location', 'email_subject', 'email_body',
                  'source', 'scraped_at']
    
    with open(output_path, 'w', newline='', encoding=config.CSV_ENCODING) as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
        writer.writeheader()
        for biz in businesses_with_emails:
            writer.writerow(biz)
    
    print(f"\n{Fore.GREEN}📧 Exported {len(businesses_with_emails)} emails to: {output_path}{Style.RESET_ALL}")


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="✉️ Email Template Generator - Create personalized outreach emails",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python email_generator.py --input output/dentists_austin_tx.csv --template cold-outreach
  python email_generator.py --input output/dentists_austin_tx.csv --ai
  python email_generator.py --input output/dentists_austin_tx.csv --template cold-outreach \\
    --your-name "Jay" --your-company "Acme Solutions" \\
    --meeting-link "https://calendly.com/jay/30min"
    
Templates: cold-outreach, follow-up, value-prop
        """
    )
    
    parser.add_argument('--input', '-i', required=True, help='Input CSV file from scraper')
    parser.add_argument('--template', '-t', default='cold-outreach',
                       help='Email template: cold-outreach, follow-up, value-prop (or custom file path)')
    parser.add_argument('--ai', action='store_true',
                       help='Use AI (Ollama) for personalized email generation')
    parser.add_argument('--your-name', default=None, help=f'Your name (default: {config.YOUR_NAME})')
    parser.add_argument('--your-company', default=None, help=f'Your company (default: {config.YOUR_COMPANY})')
    parser.add_argument('--your-email', default=None, help=f'Your email (default: {config.YOUR_EMAIL})')
    parser.add_argument('--meeting-link', default=None, help=f'Meeting link (default: {config.MEETING_LINK})')
    parser.add_argument('--output', '-o', default=None, help='Output CSV path')
    parser.add_argument('--preview', '-p', type=int, default=0,
                       help='Preview N generated emails before saving')
    
    args = parser.parse_args()
    
    # Build user config
    user_config = {
        'your_name': args.your_name or config.YOUR_NAME,
        'your_company': args.your_company or config.YOUR_COMPANY,
        'your_email': args.your_email or config.YOUR_EMAIL,
        'meeting_link': args.meeting_link or config.MEETING_LINK,
    }
    
    print(f"\n{Fore.WHITE}{Style.BRIGHT}{'='*60}")
    print(f"  ✉️  Email Template Generator")
    print(f"{'='*60}{Style.RESET_ALL}")
    print(f"\n  From: {user_config['your_name']} @ {user_config['your_company']}")
    print(f"  Meeting: {user_config['meeting_link']}")
    
    # Read input CSV
    if not os.path.exists(args.input):
        print(f"\n{Fore.RED}❌ Input file not found: {args.input}{Style.RESET_ALL}")
        sys.exit(1)
    
    businesses = read_business_csv(args.input)
    print(f"\n  📊 Loaded {len(businesses)} businesses from {args.input}")
    
    if not businesses:
        print(f"\n{Fore.RED}❌ No businesses found in CSV{Style.RESET_ALL}")
        sys.exit(1)
    
    # Check AI mode
    if args.ai:
        available, models = check_ollama()
        if not available:
            print(f"\n{Fore.RED}❌ Ollama not running! Start it with: ollama serve{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}   Install from: https://ollama.ai{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}   Then run: ollama pull {config.OLLAMA_MODEL}{Style.RESET_ALL}")
            print(f"\n{Fore.CYAN}   Falling back to template mode...{Style.RESET_ALL}")
            args.ai = False
        else:
            if config.OLLAMA_MODEL.split(':')[0] not in [m.split(':')[0] for m in models]:
                print(f"\n{Fore.YELLOW}⚠ Model {config.OLLAMA_MODEL} not found. Pull it:{Style.RESET_ALL}")
                print(f"   ollama pull {config.OLLAMA_MODEL}")
                print(f"\n{Fore.CYAN}   Falling back to template mode...{Style.RESET_ALL}")
                args.ai = False
            else:
                print(f"\n  🤖 Using AI mode (Ollama - {config.OLLAMA_MODEL})")
    
    if not args.ai:
        print(f"\n  📝 Using template: {args.template}")
    
    # Generate emails
    template_text = None
    if not args.ai:
        template_text = load_template(args.template)
    
    print(f"\n{Fore.CYAN}Generating emails...{Style.RESET_ALL}\n")
    
    results = []
    for i, biz in enumerate(businesses):
        if args.ai:
            email_text = generate_ai_email(biz, user_config)
            if not email_text:
                # Fallback to template
                if template_text is None:
                    template_text = load_template('cold-outreach')
                email_text = fill_template(template_text, biz, user_config)
        else:
            email_text = fill_template(template_text, biz, user_config)
        
        # Parse subject and body
        subject = ""
        body = email_text
        if email_text.lower().startswith('subject:'):
            lines = email_text.split('\n', 1)
            subject = lines[0].replace('Subject:', '').replace('subject:', '').strip()
            body = lines[1].strip() if len(lines) > 1 else ""
        
        biz['email_subject'] = subject
        biz['email_body'] = body
        results.append(biz)
        
        # Progress indicator
        if (i + 1) % 10 == 0 or i == 0:
            print(f"  ✓ Generated {i + 1}/{len(businesses)} emails")
        
        # Preview mode
        if args.preview and i < args.preview:
            print(f"\n{Fore.WHITE}{Style.BRIGHT}{'─'*50}")
            print(f"  Preview: {biz.get('name', 'Unknown')}")
            print(f"{'─'*50}{Style.RESET_ALL}")
            print(f"  {Fore.CYAN}To:{Style.RESET_ALL} {biz.get('email', 'N/A')}")
            print(f"  {Fore.CYAN}Subject:{Style.RESET_ALL} {subject}")
            print(f"  {Fore.CYAN}Body:{Style.RESET_ALL}")
            for line in body.split('\n'):
                print(f"    {line}")
            print()
    
    # Determine output path
    if args.output:
        output_path = args.output
    else:
        base = os.path.splitext(args.input)[0]
        output_path = f"{base}_emails.csv"
    
    # Export
    os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
    export_emails_csv(results, output_path)
    
    # Summary
    with_email = sum(1 for b in results if b.get('email'))
    print(f"\n{Fore.WHITE}  Summary:{Style.RESET_ALL}")
    print(f"  ├── Total emails generated: {len(results)}")
    print(f"  ├── With recipient email:   {with_email}")
    print(f"  ├── Meeting link:           {user_config['meeting_link']}")
    print(f"  └── Output:                 {output_path}")
    
    if with_email < len(results):
        print(f"\n{Fore.YELLOW}  💡 Tip: Run scraper with --find-emails to discover more addresses{Style.RESET_ALL}")
    
    print(f"\n{Fore.GREEN}{Style.BRIGHT}✅ Done! Import {output_path} into your email tool.{Style.RESET_ALL}\n")


if __name__ == '__main__':
    main()
