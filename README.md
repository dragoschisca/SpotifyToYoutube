# Spotify to YouTube Playlist Sync

**Spotify to YouTube Playlist Sync** is a Python script that automatically transfers your Spotify playlists to YouTube. It extracts all tracks from your Spotify playlists, searches for the corresponding videos on YouTube, and creates YouTube playlists containing those songs.

---

## Features

- Extracts playlists and tracks from your Spotify account.  
- Searches for each track on YouTube and retrieves the video ID.  
- Creates YouTube playlists matching your Spotify playlists.  
- Adds all found videos to the corresponding YouTube playlists.  
- Caches YouTube search results to save API quota.  
- Modular and easy-to-extend project structure.

---

## Project Structure

```text
spotify_to_youtube/
│
├── main.py                 # Main script that orchestrates the process
├── spotify/
│   └── extract_songs.py    # Module for extracting Spotify playlists and tracks
├── youtube/
│   └── youtube_search.py   # Module for searching and adding videos on YouTube
├── data/
│   └── video_cache.json    # Cache for YouTube video IDs
├── config/
│   └── client_secret.json  # OAuth 2.0 credentials for YouTube
└── .env                    # API keys for Spotify
```
## Requirements

Python 3.9+

Python libraries: pip install spotipy google-api-python-client google-auth google-auth-oauthlib python-dotenv

## Setup

Create a Spotify Developer App and add SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET in a .env file.

Create a Google Cloud Project, enable the YouTube Data API v3, and download client_secret.json into the config/ folder.

Run main.py and authenticate with your Spotify and YouTube accounts.

## Notes

The project uses caching to avoid exceeding YouTube API quota.

YouTube Data API has a daily quota of 10,000 units, so it’s recommended to test with a small subset of playlists first.

The app works in Test Users mode for OAuth, so only approved accounts can use it until Google verification is completed.
