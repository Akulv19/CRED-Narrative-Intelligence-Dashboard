from googleapiclient.discovery import build
import pandas as pd

# ---------- 1️⃣ ENTER YOUR API KEY ----------
api_key = "AIzaSyBT77ZUcdTvxIrKPk0AzYUjveKFzEo-YFg"

# ---------- 2️⃣ ENTER VIDEO URL ----------
video_url = "https://youtu.be/EUcVBDtJo5M?si=wvqMVxWCVReg-Iu5"  # or any video you want

# ❌ REMOVE this line
# video_id = video_url.split("v=")[-1]

# ✅ ADD this line (new extraction logic)
import re
match = re.search(r"(?:v=|youtu\.be/)([A-Za-z0-9_-]{11})", video_url)
video_id = match.group(1) if match else None
print("Video ID:", video_id)

# ---------- 3️⃣ CONNECT TO YOUTUBE ----------
youtube = build('youtube', 'v3', developerKey=api_key)

# ---------- 4️⃣ FETCH COMMENTS ----------
comments = []
next_page_token = None

while True:
    response = youtube.commentThreads().list(
        part='snippet',
        videoId=video_id,
        maxResults=100,
        pageToken=next_page_token,
        textFormat="plainText"
    ).execute()

    for item in response['items']:
        comment = item['snippet']['topLevelComment']['snippet']
        comments.append([
            comment['authorDisplayName'],
            comment['textDisplay'],
            comment['likeCount']
        ])

    next_page_token = response.get('nextPageToken')
    if not next_page_token:
        break

# ---------- 5️⃣ CREATE DATAFRAME ----------
df = pd.DataFrame(comments, columns=['User', 'Comment', 'Likes'])
print(df.head())

# ---------- 6️⃣ SAVE FOR ANALYSIS ----------
df.to_csv("youtube_comments.csv", index=False)
print("✅ Comments saved to youtube_comments.csv")
