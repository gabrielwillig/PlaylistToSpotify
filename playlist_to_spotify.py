# salvar como transfer_deezer_para_spotify.py
# pip install spotipy requests
from os import getenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import time
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = getenv("CLIENT_ID")
CLIENT_SECRET = getenv("CLIENT_SECRET")
REDIRECT_URI = getenv("REDIRECT_URI")
USERNAME = getenv("USERNAME")

SCOPE = "playlist-modify-public playlist-modify-private"

# File containing the list of tracks to add (one per line)
# Format per line: "Artist - Title" or "Title - Artist"
INPUT_FILE = "tracks.txt"

# Playlist settings
NEW_PLAYLIST_NAME = "☁️"
DESCRIPTION = "Playlist from a .txt file imported to Spotify - gWillig"
IS_PUBLIC_PLAYLIST = False

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=REDIRECT_URI,
        scope=SCOPE,
        username=USERNAME,
    )
)

# Create the playlist
playlist = sp.user_playlist_create(
    USERNAME, NEW_PLAYLIST_NAME, public=IS_PUBLIC_PLAYLIST, description=DESCRIPTION
)
playlist_id = playlist.get("id")
if not playlist_id:
    raise ValueError("Cannot find the created playlist ID.")

print(f"Playlist created with Name: {NEW_PLAYLIST_NAME}, ID: {playlist_id}")


def search_track(line):
    # Expecting line format: "Artist - Title" or "Title - Artist"
    q = line.strip()
    if not q:
        return None
    # Uses the safest search: artist + track
    res = sp.search(q=q, limit=5, type="track")
    items = res.get("tracks", {}).get("items", [])
    if items:
        return items[0]["uri"]
    return None


uris_to_add = []
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    for i, line in enumerate(f):
        line = line.strip()
        if not line:
            continue
        uri = search_track(line)
        if uri:
            uris_to_add.append(uri)
            print(f"{i+1}: Found -> {line}")
        else:
            print(f"{i+1}: NOT Found -> {line}")
        # small delay
        time.sleep(0.2)

# Batch add tracks to the playlist (max 100 per request)
for i in range(0, len(uris_to_add), 100):
    chunk = uris_to_add[i : i + 100]
    sp.playlist_add_items(playlist_id, chunk)
    print(f"Added {len(chunk)} tracks (batch {(i//100)+1})")
    time.sleep(0.5)

print("Transfer complete. Tracks added:", len(uris_to_add))
