import asyncio
import edge_tts

async def generate_voiceover(text, output_path, voice="en-US-AndrewNeural", rate="+15%"):
    """
    Generates an MP3 voiceover file using Edge-TTS. 
    Supports hi-IN (Hindi) and en-US (English).
    """
    communicate = edge_tts.Communicate(text, voice, rate=rate, pitch="+2Hz")
    await communicate.save(output_path)
    print(f"✅ Voiceover saved: {output_path} (Voice: {voice})")

def voice_gen_sync(text, output_path, voice="en-US-AndrewNeural", rate="+15%"):
    asyncio.run(generate_voiceover(text, output_path, voice, rate))

if __name__ == "__main__":
    test_text = "This is a test script for a viral reel. Make sure to follow for more tips!"
    output = "test_voiceover.mp3"
    voice_gen_sync(test_text, output)
