def capture_interest(memory, input):
    text = input.get("transcript", "").lower()

    yes = ["yes", "yeah", "okay", "interested", "ஆம்", "ஆமாம்"]
    no = ["no", "not", "nope", "வெண்டாம்", "வேண்டாம்"]

    if any(w in text for w in yes):
        memory["interest"] = True
        return {
            "say": "நன்றி! உங்கள் ஆர்வத்தை பதிவு செய்துள்ளோம்." if memory["language"] == "tamil"
                   else "Thank you! Your interest has been recorded.",
            "next": "end_call"
        }

    if any(w in text for w in no):
        memory["interest"] = False
        return {
            "say": "சரி நன்றி." if memory["language"] == "tamil"
                   else "Alright, thank you.",
            "next": "end_call"
        }

    return {
        "say": "சற்றுத் தெளிவாகச் சொல்கிறீர்களா?" if memory["language"] == "tamil"
               else "Could you clarify?",
        "next": "capture_interest"
    }
