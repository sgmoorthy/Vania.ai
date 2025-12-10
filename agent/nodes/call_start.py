def call_start(memory, input=None):
    memory["language"] = "english"

    return {
        "say": "Hello! I'm calling from Vania Health regarding a new family insurance plan. Do you have two minutes to talk?",
        "next": "detect_language"
    }
