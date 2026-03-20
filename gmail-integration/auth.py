#!/usr/bin/env python3
"""
Gmail API OAuth2 Authentication Flow
=====================================
Step 1: Run this script → prints auth URL
Step 2: User visits URL, grants access, copies auth code
Step 3: Run with --code <auth_code> to exchange for tokens
"""

import os
import sys
import json

os.environ['OAUTHLIB_RELAX_TOKEN_SCOPE'] = '1'

from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials

# Gmail + Calendar scopes
SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.send',
    'https://www.googleapis.com/auth/gmail.modify',
    'https://www.googleapis.com/auth/gmail.labels',
    'https://www.googleapis.com/auth/calendar',
    'https://www.googleapis.com/auth/calendar.events',
]

CLIENT_SECRET = os.path.join(os.path.dirname(__file__), 'client_secret.json')
TOKEN_FILE = os.path.join(os.path.dirname(__file__), 'token.json')


def create_client_secret():
    """Create OAuth client secret file for Gmail."""
    # Reuse existing Google Cloud project credentials
    yt_secret = os.path.expanduser('~/.openclaw/workspace/youtube-automation/client_secret.json')
    if os.path.exists(yt_secret):
        with open(yt_secret) as f:
            data = json.load(f)
        # Copy to gmail-integration directory
        with open(CLIENT_SECRET, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"✅ Using existing OAuth credentials from YouTube project")
        return True
    else:
        print("❌ No client_secret.json found. Need to create OAuth credentials.")
        return False


def generate_auth_url():
    """Generate the OAuth authorization URL."""
    if not os.path.exists(CLIENT_SECRET):
        if not create_client_secret():
            return None
    
    flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET, SCOPES)
    flow.redirect_uri = 'http://localhost'
    
    auth_url, _ = flow.authorization_url(
        access_type='offline',
        include_granted_scopes='true',
        prompt='consent'
    )
    
    return auth_url


def exchange_code(auth_code):
    """Exchange authorization code for access/refresh tokens."""
    if not os.path.exists(CLIENT_SECRET):
        print("❌ No client_secret.json found")
        return None
    
    flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET, SCOPES)
    flow.redirect_uri = 'http://localhost'
    
    flow.fetch_token(code=auth_code)
    creds = flow.credentials
    
    # Save token
    token_data = {
        'token': creds.token,
        'refresh_token': creds.refresh_token,
        'token_uri': creds.token_uri,
        'client_id': creds.client_id,
        'client_secret': creds.client_secret,
        'scopes': creds.scopes and list(creds.scopes),
    }
    
    with open(TOKEN_FILE, 'w') as f:
        json.dump(token_data, f, indent=2)
    os.chmod(TOKEN_FILE, 0o600)
    
    print(f"✅ Tokens saved to {TOKEN_FILE}")
    return creds


def test_connection():
    """Test Gmail API connection."""
    if not os.path.exists(TOKEN_FILE):
        print("❌ No token.json found. Run auth first.")
        return False
    
    from googleapiclient.discovery import build
    from google.oauth2.credentials import Credentials
    
    with open(TOKEN_FILE) as f:
        token_data = json.load(f)
    
    creds = Credentials(
        token=token_data['token'],
        refresh_token=token_data['refresh_token'],
        token_uri=token_data['token_uri'],
        client_id=token_data['client_id'],
        client_secret=token_data['client_secret'],
        scopes=token_data.get('scopes'),
    )
    
    service = build('gmail', 'v1', credentials=creds)
    profile = service.users().getProfile(userId='me').execute()
    print(f"✅ Connected to: {profile['emailAddress']}")
    print(f"   Messages: {profile['messagesTotal']}")
    print(f"   Threads: {profile['threadsTotal']}")
    return True


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--code':
        if len(sys.argv) < 3:
            print("Usage: python3 auth.py --code <AUTH_CODE>")
            sys.exit(1)
        exchange_code(sys.argv[2])
        test_connection()
    elif len(sys.argv) > 1 and sys.argv[1] == '--test':
        test_connection()
    else:
        url = generate_auth_url()
        if url:
            print(f"\n🔗 Open this URL in your browser and authorize access:\n")
            print(url)
            print(f"\n📋 After authorizing, copy the code and run:")
            print(f"   python3 auth.py --code <PASTE_CODE_HERE>")
