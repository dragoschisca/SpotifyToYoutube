from spotify.extractSongs import get_playlists_with_songs
from youtube.youtubeSearch import search_video
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
from dotenv import load_dotenv

load_dotenv()

# Spotify setup
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=os.getenv("SPOTIFY_CLIENT_ID"),
    client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
    redirect_uri="http://127.0.0.1:8888/",
    scope="playlist-read-private playlist-read-collaborative"
))

# YouTube OAuth
SCOPES = ["https://www.googleapis.com/auth/youtube"]
flow = InstalledAppFlow.from_client_secrets_file(
    "config/client_secret.json",
    SCOPES
)
credentials = flow.run_local_server(port=0)
youtube = build("youtube", "v3", credentials=credentials)

playlisturi = get_playlists_with_songs(sp)

for playlist_name, songs in playlisturi.items():
    print(f"\nCreare playlist YouTube pentru: {playlist_name}")

    # Creează playlist YouTube
    playlist = youtube.playlists().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": playlist_name,
                "description": "Creat automat din Spotify"
            },
            "status": {
                "privacyStatus": "private"
            }
        }
    ).execute()
    playlist_id = playlist["id"]

    for song in songs:
        try:
            video_id = search_video(youtube, song)
            youtube.playlistItems().insert(
                part="snippet",
                body={
                    "snippet": {
                        "playlistId": playlist_id,
                        "resourceId": {
                            "kind": "youtube#video",
                            "videoId": video_id
                        }
                    }
                }
            ).execute()
            print(f"{song} → {video_id}")
        except Exception as e:
            print(f"Eroare la {song}: {e}")
