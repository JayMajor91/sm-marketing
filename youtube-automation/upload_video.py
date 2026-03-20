#!/usr/bin/env python3
"""
BeginnerAI — YouTube Uploader
Uploads videos to YouTube via the Data API v3.
"""

import os
import json
import datetime

os.environ['OAUTHLIB_RELAX_TOKEN_SCOPE'] = '1'

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

TOKEN_FILE = os.path.join(os.path.dirname(__file__), "token.json")
CONFIG_FILE = os.path.join(os.path.dirname(__file__), "config.json")
UPLOAD_LOG = os.path.join(os.path.dirname(__file__), "upload_log.json")


def get_youtube_service():
    """Authenticate and return YouTube API service."""
    with open(TOKEN_FILE) as f:
        token_data = json.load(f)

    creds = Credentials(
        token=token_data['token'],
        refresh_token=token_data['refresh_token'],
        token_uri=token_data['token_uri'],
        client_id=token_data['client_id'],
        client_secret=token_data['client_secret'],
    )

    if creds.expired or not creds.valid:
        creds.refresh(Request())
        # Save refreshed token
        token_data['token'] = creds.token
        with open(TOKEN_FILE, 'w') as f:
            json.dump(token_data, f, indent=2)

    return build('youtube', 'v3', credentials=creds)


def upload_video(video_path, title, description, tags=None, thumbnail_path=None,
                 category_id="28", privacy="public", is_short=False):
    """Upload a video to YouTube."""
    youtube = get_youtube_service()

    # If it's a short, add #Shorts to title
    if is_short and "#Shorts" not in title:
        title = f"{title} #Shorts"

    body = {
        "snippet": {
            "title": title[:100],  # YouTube title limit
            "description": description[:5000],
            "tags": tags or [],
            "categoryId": category_id,  # 28 = Science & Technology
            "defaultLanguage": "en",
            "defaultAudioLanguage": "en",
        },
        "status": {
            "privacyStatus": privacy,
            "selfDeclaredMadeForKids": False,
        }
    }

    print(f"⬆️  Uploading: {title}")
    print(f"   File: {video_path} ({os.path.getsize(video_path) / 1024 / 1024:.1f} MB)")

    media = MediaFileUpload(
        video_path,
        mimetype="video/mp4",
        resumable=True,
        chunksize=5 * 1024 * 1024  # 5MB chunks
    )

    request = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media
    )

    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"   Progress: {int(status.progress() * 100)}%")

    video_id = response["id"]
    video_url = f"https://youtu.be/{video_id}"
    print(f"✅ Uploaded! {video_url}")

    # Set thumbnail if provided
    if thumbnail_path and os.path.exists(thumbnail_path):
        try:
            youtube.thumbnails().set(
                videoId=video_id,
                media_body=MediaFileUpload(thumbnail_path, mimetype="image/jpeg")
            ).execute()
            print(f"✅ Thumbnail set!")
        except Exception as e:
            print(f"⚠️  Thumbnail failed (may need channel verification): {e}")

    # Log the upload
    log_entry = {
        "video_id": video_id,
        "title": title,
        "url": video_url,
        "uploaded_at": datetime.datetime.utcnow().isoformat(),
        "type": "short" if is_short else "video",
        "file_path": video_path,
        "privacy": privacy,
    }
    _append_log(log_entry)

    return video_id, video_url


def upload_from_script(script_path, video_path, thumbnail_path=None, privacy="public"):
    """Upload a video using metadata from its script file."""
    with open(script_path) as f:
        script_data = json.load(f)

    title = script_data["title"]
    description = script_data.get("description", "")
    tags = script_data.get("tags", [])
    is_short = script_data.get("type") == "short"

    # Auto-detect thumbnail
    if not thumbnail_path:
        thumb_guess = video_path.replace(".mp4", "_thumb.jpg")
        if os.path.exists(thumb_guess):
            thumbnail_path = thumb_guess

    return upload_video(
        video_path=video_path,
        title=title,
        description=description,
        tags=tags,
        thumbnail_path=thumbnail_path,
        privacy=privacy,
        is_short=is_short,
    )


def _append_log(entry):
    """Append to upload log."""
    log = []
    if os.path.exists(UPLOAD_LOG):
        with open(UPLOAD_LOG) as f:
            log = json.load(f)
    log.append(entry)
    with open(UPLOAD_LOG, "w") as f:
        json.dump(log, f, indent=2)


def get_channel_stats():
    """Get current channel statistics."""
    youtube = get_youtube_service()
    response = youtube.channels().list(part='snippet,statistics', mine=True).execute()

    if response.get('items'):
        ch = response['items'][0]
        return {
            "name": ch["snippet"]["title"],
            "id": ch["id"],
            "subscribers": ch["statistics"].get("subscriberCount", "hidden"),
            "videos": ch["statistics"].get("videoCount", 0),
            "views": ch["statistics"].get("viewCount", 0),
        }
    return None


if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 3:
        script_path = sys.argv[1]
        video_path = sys.argv[2]
        thumb = sys.argv[3] if len(sys.argv) > 3 else None
        privacy = sys.argv[4] if len(sys.argv) > 4 else "public"
        upload_from_script(script_path, video_path, thumb, privacy)
    elif len(sys.argv) == 2 and sys.argv[1] == "--stats":
        stats = get_channel_stats()
        if stats:
            print(f"Channel: {stats['name']}")
            print(f"Subscribers: {stats['subscribers']}")
            print(f"Videos: {stats['videos']}")
            print(f"Views: {stats['views']}")
    else:
        print("Usage:")
        print("  python3 upload_video.py <script.json> <video.mp4> [thumbnail.jpg] [privacy]")
        print("  python3 upload_video.py --stats")
