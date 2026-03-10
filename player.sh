#!/usr/bin/env bash

# Helper to check if running in Android Termux
is_android() {
    if [[ -n "$PREFIX" && "$PREFIX" == *"com.termux"* ]]; then
        return 0 # true
    else
        return 1 # false
    fi
}

play_video() {
    local video_id="$1"
    local quality="${2:-720}"
    local speed="${3:-1}"
    local url="https://youtube.com/watch?v=${video_id}"

    if is_android; then
        echo "Resolving stream URL for Android..."
        local stream_url
        
        # Get actual stream URL using yt-dlp
        if [[ "$quality" == "best" ]]; then
            local fmt="b"
        else
            local fmt="b[height<=${quality}]/b"
        fi
        
        # Capture the first line of output
        stream_url=$(yt-dlp -f "$fmt" -g "$url" 2>/dev/null | head -n 1)

        # Fallback to the raw URL if yt-dlp fails
        if [[ -z "$stream_url" ]]; then
            stream_url="$url"
        fi

        # Open in Android mpv app
        am start --user 0 \
            -a android.intent.action.VIEW \
            -d "$stream_url" \
            -n is.xyz.mpv/.MPVActivity >/dev/null 2>&1
        return
    fi

    # Standard desktop playback
    if [[ "$quality" == "best" ]]; then
        local fmt="best"
    else
        local fmt="bestvideo[height<=${quality}]+bestaudio/best"
    fi

    mpv --ytdl-format="$fmt" --speed="$speed" "$url"
}

play_audio() {
    local video_id="$1"
    local url="https://youtube.com/watch?v=${video_id}"

    if is_android; then
        echo "Resolving audio stream URL for Android..."
        local stream_url
        
        stream_url=$(yt-dlp -f bestaudio -g "$url" 2>/dev/null | head -n 1)

        # Fallback to raw URL if yt-dlp fails
        if [[ -z "$stream_url" ]]; then
            stream_url="$url"
        fi

        # Open in Android mpv app
        am start --user 0 \
            -a android.intent.action.VIEW \
            -d "$stream_url" \
            -n is.xyz.mpv/.MPVActivity >/dev/null 2>&1
        return
    fi

    # Standard desktop playback
    mpv --force-window=yes --no-video "$url"
}

download_video() {
    local video_id="$1"
    local url="https://youtube.com/watch?v=${video_id}"

    yt-dlp "$url"
}

# Example usage (Uncomment to test directly)
# play_video "jNQXAC9IVRw"
