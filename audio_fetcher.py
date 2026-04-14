import os
import subprocess
import json

def download_trending_audio(query, output_dir="assets/music"):
    """
    Searches for a song on YouTube and downloads the audio using yt-dlp.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    filename = query.replace(" ", "_").lower() + ".mp3"
    output_path = os.path.join(output_dir, filename)
    
    if os.path.exists(output_path):
        print(f"Audio already exists: {output_path}")
        return output_path
        
    print(f"🎬 Searching & Downloading trending audio: {query}...")
    
    # yt-dlp command to search for the query, extract audio, and keep only 30-60 seconds
    try:
        command = [
            "yt-dlp",
            f"ytsearch1:{query}",
            "--extract-audio",
            "--audio-format", "mp3",
            "--output", output_path,
            "--postprocessor-args", "ffmpeg:-ss 00:00:00 -t 00:00:30", 
            "--no-playlist",
            "--user-agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "--add-header", "Accept:text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
            "--add-header", "Accept-Language:en-US,en;q=0.5"
        ]
        
        subprocess.run(command, check=True)
        print(f"✅ Downloaded: {output_path}")
        return output_path
    except Exception as e:
        print(f"❌ Error downloading audio: {e}")
        return None

if __name__ == "__main__":
    # Test with a trending song
    download_trending_audio("Trending Reels Instrumental Lofi")
