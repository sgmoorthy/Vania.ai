def pitch_product(memory, input=None):
    if memory["language"] == "tamil":
        return {
            "say": "எங்கள் புதிய மருத்துவ காப்பீட்டில் குடும்பம் முழுவதும் பயன்பெறலாம். இதில் ஆர்வம் உள்ளதா?",
            "next": "capture_interest"
        }

    return {
        "say": "Our new health plan covers your entire family with cashless treatment. Are you interested?",
        "next": "capture_interest"
    }
