import requests
import os

def download_file(url, filename):
    music_dir = "assets/music"
    if not os.path.exists(music_dir):
        os.makedirs(music_dir)
    
    filepath = os.path.join(music_dir, filename)
    print(f"📥 Downloading: {filename} from {url}...")
    
    try:
        response = requests.get(url, stream=True, timeout=15)
        response.raise_for_status()
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"✅ Success: {filepath}")
        return True
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False

if __name__ == "__main__":
    # Curated High-Quality Royalty Free tracks
    tracks = [
        ("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-8.mp3", "trending_lofi_beat.mp3"),
        ("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3", "energetic_viral_track.mp3"),
        ("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3", "lush_life_style.mp3")
    ]
    
    for url, name in tracks:
        download_file(url, name)
