import os
import requests
from dotenv import load_dotenv

load_dotenv()

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")

def fetch_background_video(query, output_path, orientation="portrait"):
    """
    Searches Pexels for a vertical (portrait) video matching the query and downloads it.
    """
    if not PEXELS_API_KEY:
        print("Error: PEXELS_API_KEY not found in environment variables.")
        return False
    
    url = f"https://api.pexels.com/videos/search?query={query}&per_page=1&orientation={orientation}"
    headers = {"Authorization": PEXELS_API_KEY}
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        if not data.get("videos"):
            print(f"No videos found for query: {query}")
            return False
        
        video_url = data["videos"][0]["video_files"][0]["link"]
        print(f"Downloading video for: {query} -> {video_url}")
        
        # Download the video
        video_response = requests.get(video_url, stream=True)
        video_response.raise_for_status()
        
        with open(output_path, 'wb') as f:
            for chunk in video_response.iter_content(chunk_size=1024):
                if chunk:
                    f.write(chunk)
        
        print(f"Video saved at: {output_path}")
        return True
    
    except Exception as e:
        print(f"Error fetching video from Pexels: {e}")
        return False

if __name__ == "__main__":
    test_query = "modern city vertical"
    output = "test_video.mp4"
    if fetch_background_video(test_query, output):
        print("Success!")
    else:
        print("Failed.")
