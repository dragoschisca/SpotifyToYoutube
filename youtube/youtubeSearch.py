import json
import os
from googleapiclient.discovery import build

CACHE_FILE = "data/video_cache.json"

if os.path.exists(CACHE_FILE):
    with open(CACHE_FILE, "r", encoding="utf-8") as f:
        video_cache = json.load(f)
else:
    video_cache = {}

def search_video(youtube, query):
    if query in video_cache:
        return video_cache[query]

    request = youtube.search().list(
        part="snippet",
        q=query,
        maxResults=1,
        type="video"
    )
    response = request.execute()
    video_id = response["items"][0]["id"]["videoId"]

    video_cache[query] = video_id
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(video_cache, f, ensure_ascii=False, indent=2)

    return video_id
