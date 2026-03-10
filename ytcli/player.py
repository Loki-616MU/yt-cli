import subprocess
import os

def is_android():
    # Detect if running in Termux on Android
    return 'PREFIX' in os.environ and 'com.termux' in os.environ['PREFIX']

def play_video(video_id, quality="720", speed="1"):
    url = f"https://youtube.com/watch?v={video_id}"

    if is_android():
        # Get actual stream URL using yt-dlp
        try:
             # Force yt-dlp to return a single pre-merged video+audio format (b or best)
             # If we use bestvideo+bestaudio, yt-dlp -g prints TWO URLs, and am start -d only takes one.
             if quality == "best":
                 fmt = "b"
             else:
                 fmt = f"b[height<={quality}]/b"
                 
             result = subprocess.run(
                 ["yt-dlp", "-f", fmt, "-g", url], 
                 capture_output=True, text=True, check=True
             )
             stream_url = result.stdout.strip().split('\n')[0] # Get the first URL
        except Exception:
             stream_url = url # fallback to raw url if it fails

        # Open in Android mpv app
        subprocess.run([
            "am", "start", "--user", "0", 
            "-a", "android.intent.action.VIEW", 
            "-d", stream_url, 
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
        try:
             # get best audio only
             result = subprocess.run(
                 ["yt-dlp", "-f", "bestaudio", "-g", url], 
                 capture_output=True, text=True, check=True
             )
             stream_url = result.stdout.strip().split('\n')[0]
        except Exception:
             stream_url = url

        subprocess.run([
            "am", "start", "--user", "0", 
            "-a", "android.intent.action.VIEW", 
            "-d", stream_url, 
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
