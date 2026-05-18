import yt_dlp

url = "https://www.bbc.com/ws/av-embeds/articles/cwygkel33xno/p0mmn7rv/yo"

ydl_opts = {
    "outtmpl": "%(title)s.%(ext)s",
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])
