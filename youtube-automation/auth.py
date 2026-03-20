#!/usr/bin/env python3
"""
YouTube OAuth2 Authentication
==============================
Generates an auth URL for the user to visit, then exchanges the code for tokens.
Uses localhost redirect (OOB flow is deprecated by Google).
"""

import json
import os
import sys
from urllib.parse import urlencode, urlparse, parse_qs

CLIENT_SECRET = os.path.join(os.path.dirname(__file__), "client_secret.json")
TOKEN_FILE = os.path.join(os.path.dirname(__file__), "token.json")

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube",
    "https://www.googleapis.com/auth/youtube.force-ssl",
]

# Read client config
with open(CLIENT_SECRET) as f:
    _config = json.load(f)
    _installed = _config.get("installed", _config.get("web", {}))
    CLIENT_ID = _installed["client_id"]
    CLIENT_SECRET_VALUE = _installed["client_secret"]
    TOKEN_URI = _installed.get("token_uri", "https://oauth2.googleapis.com/token")

REDIRECT_URI = "http://localhost"


def get_auth_url():
    """Generate the OAuth2 authorization URL."""
    params = {
        "client_id": CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "response_type": "code",
        "scope": " ".join(SCOPES),
        "access_type": "offline",
        "prompt": "consent",
    }
    url = f"https://accounts.google.com/o/oauth2/auth?{urlencode(params)}"
    return url


def exchange_code(code):
    """Exchange the authorization code for tokens."""
    import requests
    
    resp = requests.post(TOKEN_URI, data={
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET_VALUE,
        "code": code,
        "grant_type": "authorization_code",
        "redirect_uri": REDIRECT_URI,
    })
    
    if resp.status_code != 200:
        print(f"❌ Token exchange failed: {resp.status_code}")
        print(resp.text)
        return None
    
    token_data = resp.json()
    
    # Save token
    save_data = {
        "token": token_data.get("access_token"),
        "refresh_token": token_data.get("refresh_token"),
        "token_uri": TOKEN_URI,
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET_VALUE,
        "scopes": SCOPES,
        "expires_in": token_data.get("expires_in"),
    }
    with open(TOKEN_FILE, "w") as f:
        json.dump(save_data, f, indent=2)
    
    print(f"✅ Token saved to {TOKEN_FILE}")
    return save_data


def wait_for_callback():
    """Start a tiny HTTP server to catch the OAuth callback."""
    from http.server import HTTPServer, BaseHTTPRequestHandler
    
    code = [None]
    
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            query = parse_qs(urlparse(self.path).query)
            if "code" in query:
                code[0] = query["code"][0]
                self.send_response(200)
                self.send_header("Content-Type", "text/html")
                self.end_headers()
                self.wfile.write(b"<h1>Authorization successful!</h1><p>You can close this tab.</p>")
            else:
                self.send_response(400)
                self.send_header("Content-Type", "text/html")
                self.end_headers()
                error = query.get("error", ["unknown"])[0]
                self.wfile.write(f"<h1>Authorization failed: {error}</h1>".encode())
            
        def log_message(self, *args):
            pass  # Suppress logs
    
    server = HTTPServer(("localhost", 80), Handler)
    print("Waiting for authorization callback on http://localhost:8085 ...")
    server.handle_request()
    server.server_close()
    return code[0]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--exchange":
        # Manual code exchange
        code = sys.argv[2] if len(sys.argv) > 2 else input("Paste authorization code: ")
        exchange_code(code.strip())
    
    elif len(sys.argv) > 1 and sys.argv[1] == "--listen":
        # Auto mode: print URL + listen for callback
        url = get_auth_url()
        print(f"\n🔗 Visit this URL to authorize:\n\n{url}\n")
        code = wait_for_callback()
        if code:
            print(f"\n📥 Got authorization code. Exchanging for token...")
            exchange_code(code)
        else:
            print("❌ No authorization code received.")
    
    else:
        # Default: just print the URL
        url = get_auth_url()
        print(f"\n🔗 Visit this URL to authorize:\n\n{url}\n")
        print("Options:")
        print(f"  python3 auth.py --exchange CODE    (paste the code manually)")
        print(f"  python3 auth.py --listen           (auto-catch the callback)")
