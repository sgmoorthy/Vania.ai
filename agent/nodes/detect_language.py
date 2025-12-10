from openai import OpenAI
client = OpenAI()

def detect_language(memory, input):
    transcript = input.get("transcript", "")
    
    # Simple guard for empty input
    if not transcript:
        return {
            "say": "Could you please say that again?",
            "next": "detect_language"
        }

    result = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Identify language: tamil or english."},
            {"role": "user", "content": transcript}
        ]
    )

    detected = result.choices[0].message.content.strip().lower()
    lang = "tamil" if "tamil" in detected else "english"

    memory["language"] = lang

    return {
        "say": "நன்றி! நான் தமிழ் மொழியில் தொடர்கிறேன்." if lang == "tamil"
               else "Great, continuing in English.",
        "next": "pitch_product",
        "memory_updates": {"language": lang}
    }
