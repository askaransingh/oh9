import os
import json
from dotenv import load_dotenv

load_dotenv()

# Determine which AI to use
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GROQ_API_KEY:
    from groq import Groq
    client = Groq(api_key=GROQ_API_KEY)
    print("Using Groq API for script generation.")
elif GEMINI_API_KEY:
    import google.generativeai as genai
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')
    print("Using Gemini API for script generation.")
else:
    print("Error: No AI API key found.")

def _extract_json_object(text: str) -> str:
    """Strip optional markdown fences; return inner JSON string."""
    text = text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    return text


def generate_bilingual_scripts(niche):
    prompt = f"""
    Generate one 'Elite Viral' reel script in ENGLISH and one in HINDI for the niche: '{niche}'.
    
    They must be identical in meaning but optimized for their respective languages.
    
    Requirements:
    1. **Emotional Trigger Hook**: Address a deep pain point or desire instantly.
    2. **Psychological Tension**: Build a gap between where the viewer is and where they want to be.
    3. **Circular Loop**: The script must loop perfectly.
    4. **AI Image Prompts**: Provide exactly 5 HIGHLY DETAILED English image generation prompts per language (cinematic, photorealistic, evocative). Each describes a full scene aligned with the script.
    
    Output rules (critical):
    - Return ONLY a single JSON object, no markdown, no commentary.
    - For Hindi hook, script, and image_prompts: type Devanagari directly as UTF-8 characters inside the JSON strings. Do NOT use \\uXXXX unicode escapes for Hindi.
    - Escape double quotes inside strings as \\" only; all other characters must be valid JSON string content.
    
    Use this exact shape (replace ... with your content):
    {{
      "english": {{ "hook": "...", "script": "...", "image_prompts": ["...", "...", "...", "...", "..."], "voice": "en-US-AndrewNeural", "music": "Phonk" }},
      "hindi": {{ "hook": "...", "script": "...", "image_prompts": ["...", "...", "...", "...", "..."], "voice": "hi-IN-MadhurNeural", "music": "Indian Cinematic" }}
    }}
    """
    
    if GROQ_API_KEY:
        # Do not use response_format=json_object: Groq validates model output strictly; Hindi \\u escapes
        # from the model are often invalid JSON and return 400 before we can parse or repair.
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.3-70b-versatile",
            temperature=0.8,
        )
        content = _extract_json_object(response.choices[0].message.content or "")
    elif GEMINI_API_KEY:
        response = model.generate_content(prompt)
        content = _extract_json_object(response.text or "")
    else:
        return None
    
    try:
        return json.loads(content)
    except Exception as e:
        print(f"Error parsing AI response: {e}")
        return None

if __name__ == "__main__":
    scripts = generate_bilingual_scripts("Entrepreneurship Success")
    print(json.dumps(scripts, indent=2))
