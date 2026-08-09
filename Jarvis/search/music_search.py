import time
from yt_dlp import YoutubeDL
import vlc


def musicSearch(song_name):

    print(f"Searching: {song_name}")

    ydl_opts = {
        "format": "bestaudio/best",
        "quiet": True
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(
            f"ytsearch1:{song_name.partition("audio")[2].strip()}",
            download=False
        )

        video = info["entries"][0]

        print("Found:", video["title"])

        audio_url = video["url"]


    player = vlc.MediaPlayer(audio_url)
    player.play()

    while True:
        time.sleep(1)
