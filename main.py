import os
import random
from dotenv import load_dotenv
from script_gen import generate_bilingual_scripts
from voice_engine import voice_gen_sync
from media_fetcher import fetch_background_video
from video_assembler import assemble_reel_ai

load_dotenv()

OUTPUT_DIR = "output"
TEMP_DIR = "temp"
MUSIC_DIR = "assets/music"

# Ensure dirs
for d in [OUTPUT_DIR, TEMP_DIR, MUSIC_DIR]:
    if not os.path.exists(d): os.makedirs(d)

def generate_elite_pair(niche):
    print(f"🔥 Starting ELITE Bilingual Production for: {niche}")
    
    # 1. Generate Bilingual Scripts
    scripts = generate_bilingual_scripts(niche)
    if not scripts:
        print("❌ Error: AI Script Generation failed.")
        return

    # 2. Loop through both languages
    for lang in ["english", "hindi"]:
        data = scripts[lang]
        is_hindi = (lang == "hindi")
        print(f"\n🌍 Processing {lang.upper()} Version...")
        
        voice_path = os.path.join(TEMP_DIR, f"voice_{lang}.mp3")
        voice_gen_sync(data["script"], voice_path, voice=data["voice"])
        
        # 3. Visual Strategy (Hyper-Specific)
        # We search for high-end cinematic visuals matching the script
        prompts = data.get("image_prompts", ["cinematic", "photorealistic"])
        visual_paths = []
        
        for idx, p in enumerate(prompts[:5]): # Use top 5 visual scenes
            v_path = os.path.join(TEMP_DIR, f"visual_{lang}_{idx}.mp4")
            # We search Pexels for these specific AI-prompt-like keywords
            if fetch_background_video(p, v_path):
                visual_paths.append(v_path)
        
        # 4. Assembly
        output_name = f"ELITE_{lang}_{niche.replace(' ', '_')}.mp4"
        output_path = os.path.join(OUTPUT_DIR, output_name)
        
        # Try to find music
        music_file = None
        style = data.get("music", "Phonk").lower()
        possible_music = [f for f in os.listdir(MUSIC_DIR) if style in f.lower()]
        if possible_music:
            music_file = os.path.join(MUSIC_DIR, random.choice(possible_music))
            
        success = assemble_reel_ai(
            visual_paths,
            voice_path,
            output_path,
            captions_text=data["script"],
            hook_text=data["hook"],
            music_path=music_file,
            is_hindi=is_hindi
        )
        
        if success:
            print(f"✅ ELITE {lang.upper()} REEL READY: {output_path}")

if __name__ == "__main__":
    import sys
    target_niche = "Success Mindset"
    if len(sys.argv) > 1:
        target_niche = sys.argv[1]
    
    generate_elite_pair(target_niche)
