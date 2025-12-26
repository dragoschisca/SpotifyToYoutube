import os
import spotipy
from spotipy.oauth2 import SpotifyOAuth

def get_playlists_with_songs(sp):
    songsByPlaylist = {}

    playlists = sp.current_user_playlists()

    for playlist in playlists['items']:
        name = playlist['name']
        pid = playlist['id']

        songsByPlaylist[name] = []

        results = sp.playlist_items(pid)
        for item in results['items']:
            track = item['track']
            if track:
                title = track['name']
                artist = track['artists'][0]['name']
                songsByPlaylist[name].append(f"{title} {artist}")

    return songsByPlaylist
