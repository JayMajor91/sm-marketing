#!/usr/bin/env python3
"""Exchange an OAuth2 authorization code for tokens."""
import os
import sys
import json

os.environ['OAUTHLIB_RELAX_TOKEN_SCOPE'] = '1'

from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = [
    'https://www.googleapis.com/auth/youtube.upload',
    'https://www.googleapis.com/auth/youtube',
    'https://www.googleapis.com/auth/youtube.force-ssl',
]

CLIENT_SECRET = os.path.join(os.path.dirname(__file__), 'client_secret.json')
TOKEN_FILE = os.path.join(os.path.dirname(__file__), 'token.json')

code = sys.argv[1] if len(sys.argv) > 1 else input("Paste authorization code: ")

flow = InstalledAppFlow.from_client_secrets_file(
    CLIENT_SECRET,
    scopes=SCOPES,
    redirect_uri='http://localhost'
)

flow.fetch_token(code=code.strip())
creds = flow.credentials

token_data = {
    'token': creds.token,
    'refresh_token': creds.refresh_token,
    'token_uri': creds.token_uri,
    'client_id': creds.client_id,
    'client_secret': creds.client_secret,
    'scopes': list(creds.scopes) if creds.scopes else SCOPES,
}
with open(TOKEN_FILE, 'w') as f:
    json.dump(token_data, f, indent=2)

print(f'✅ Token saved to {TOKEN_FILE}')
print(f'Refresh token: {"yes" if creds.refresh_token else "NO"}')
