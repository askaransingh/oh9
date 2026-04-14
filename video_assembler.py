import os
import random
import numpy as np
from moviepy import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip, ColorClip, ImageClip, concatenate_videoclips, CompositeAudioClip

def image_to_video_clip(img_path, duration):
    """
    Converts a static AI image into a cinematic 'AI Video' using slow zoom and pan (Ken Burns).
    """
    clip = ImageClip(img_path).with_duration(duration)
    # Ensure it fills 1080x1920
    clip = clip.resized(width=1080)
    if clip.h < 1920:
        clip = clip.resized(height=1920)
    
    # Simple cinematic zoom-in effect simulation in MoviePy 2.x
    # We use a transform that scales it slowly from 1.0 to 1.1
    def zoom(t):
        return 1 + 0.05 * (t / duration)
    
    return clip.resized(zoom).cropped(x_center=clip.w/2, y_center=clip.h/2, width=1080, height=1920)

def assemble_reel_ai(visual_assets, audio_path, output_path, captions_text, hook_text=None, music_path=None, is_hindi=False):
    """
    The ELITE AI ASSEMBLY ENGINE.
    - Uses only unique AI-generated visuals (images or videos).
    - Perfect synchronization with voice.
    - Bilingual caption support.
    """
    try:
        voice = AudioFileClip(audio_path)
        duration = voice.duration
        
        # 1. Process Visuals (AI Images/Videos)
        processed_visuals = []
        seg_dur = duration / len(visual_assets)
        
        for asset in visual_assets:
            if not os.path.exists(asset): continue
            
            if asset.lower().endswith(('.jpg', '.png', '.jpeg')):
                clip = image_to_video_clip(asset, seg_dur)
            else:
                clip = VideoFileClip(asset).resized(width=1080)
                if clip.h < 1920: clip = clip.resized(height=1920)
                clip = clip.cropped(x_center=clip.w/2, y_center=clip.h/2, width=1080, height=1920)
                
                # Critical Loop Fix
                if clip.duration < seg_dur:
                    from moviepy.video.fx import Loop
                    clip = clip.with_effects([Loop(duration=seg_dur)])
                
                clip = clip.subclipped(0, seg_dur)
            
            processed_visuals.append(clip.with_duration(seg_dur))
            
        final_visuals = concatenate_videoclips(processed_visuals, method="compose").with_duration(duration)
        
        # 2. Audio Mix
        if music_path and os.path.exists(music_path):
            bg_music = AudioFileClip(music_path).with_volume_scaled(0.12)
            if bg_music.duration < duration:
                from moviepy.audio.fx import AudioLoop
                bg_music = bg_music.with_effects([AudioLoop(duration=duration)])
            else:
                bg_music = bg_music.subclipped(0, duration)
            final_visuals = final_visuals.with_audio(CompositeAudioClip([voice, bg_music]))
        else:
            final_visuals = final_visuals.with_audio(voice)

        # 3. High-End Overlays
        overlay_clips = [final_visuals]
        
        # Progress bar
        overlay_clips.append(ColorClip(size=(1080, 10), color=(255, 0, 0)).with_duration(duration).with_position(('center', 1910)))

        # Fonts
        mac_font = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        hindi_font = "/System/Library/Fonts/KohinoorDevanagari.ttc" # Common Mac Hindi Font
        font_to_use = hindi_font if (is_hindi and os.path.exists(hindi_font)) else mac_font
        
        # Hook Header
        if hook_text:
            h_box = ColorClip(size=(1080, 180), color=(255, 255, 0)).with_duration(min(4, duration)).with_position(('center', 0))
            h_text = (TextClip(text=hook_text.upper(), font_size=88, color='black', font=font_to_use, 
                               method='caption', size=(1000, 180), text_align='center')
                      .with_position(('center', 0))
                      .with_duration(min(4, duration)))
            overlay_clips.extend([h_box, h_text])

        # Dynamic Captions (Centered, Glow Background)
        main_caption = (TextClip(text=captions_text, font_size=78, color='white', font=font_to_use, 
                                method='caption', size=(1000, None), text_align='center')
                        .with_position(('center', 'center'))
                        .with_duration(duration))
        
        cap_bg = ColorClip(size=(1080, 300), color=(0,0,0)).with_opacity(0.6).with_position(('center', 'center')).with_duration(duration)
        overlay_clips.extend([cap_bg, main_caption])
        
        # 4. Export
        final_reel = CompositeVideoClip(overlay_clips, size=(1080, 1920)).with_duration(duration)
        final_reel.write_videofile(
            output_path, 
            fps=24, 
            codec='libx264', 
            audio_codec='aac', 
            bitrate="12000k", 
            ffmpeg_params=["-pix_fmt", "yuv420p"]
        )
        return True
    except Exception as e:
        print(f"Elite Assembly Error: {e}")
        return False
