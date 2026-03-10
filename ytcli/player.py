import subprocess
import os

def is_android():
    # Detect if running in Termux on Android
    return 'PREFIX' in os.environ and 'com.termux' in os.environ['PREFIX']

def play_video(video_id, quality="720", speed="1"):
    url = f"https://youtube.com/watch?v={video_id}"

    if is_android():
        # Open in Android mpv app
        subprocess.run([
            "am", "start", "--user", "0", 
            "-a", "android.intent.action.VIEW", 
            "-d", url, 
            "-n", "is.xyz.mpv/.MPVActivity"
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return

    if quality == "best":
        fmt = "best"
    else:
        fmt = f"bestvideo[height<={quality}]+bestaudio/best"

    subprocess.run([
        "mpv",
        "--ytdl-format=" + fmt,
        "--speed=" + speed,
        url
    ])

def play_audio(video_id):
    url = f"https://youtube.com/watch?v={video_id}"

    if is_android():
        # Open in Android mpv app (audio mode behavior may depend on mpv settings)
        subprocess.run([
            "am", "start", "--user", "0", 
            "-a", "android.intent.action.VIEW", 
            "-d", url, 
            "-n", "is.xyz.mpv/.MPVActivity"
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return

    subprocess.run([
        "mpv",
        "--force-window=yes",
        "--no-video",
        url
    ])

def download_video(video_id):
    url = f"https://youtube.com/watch?v={video_id}"

    subprocess.run([
        "yt-dlp",
        url
    ])
