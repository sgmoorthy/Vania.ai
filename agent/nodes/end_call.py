def end_call(memory, input=None):
    if memory["language"] == "tamil":
        return {
            "say": "நன்றி! விரைவில் தொடர்பு கொள்கிறோம். வணக்கம்!",
            "next": None
        }

    return {
        "say": "Thank you! We will follow up soon. Goodbye!",
        "next": None
    }
