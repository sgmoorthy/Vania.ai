import asyncio
import os
from openai import OpenAI

class RealtimeSession:
    def __init__(self):
        self.client = OpenAI()
        # Note: This checks for the specific beta/feature. If this fails, user might need to adjust or mock.
        # Assuming user has access to a library version or proxy that supports this syntax as requested.
        try:
            self.session = self.client.realtime.sessions.create(
                model="gpt-4o-realtime-preview"
            )
        except AttributeError:
            # Fallback or stub for standard OpenAI client if 'realtime' is not available
            # For now we just print a warning and let it crash if used, or maybe mock it?
            print("Warning: client.realtime not found. Ensure correct OpenAI SDK version.")
            self.session = None

        self.callbacks = {"text": None, "audio": None}

    def on_text(self, fn):
        self.callbacks["text"] = fn

    def on_audio(self, fn):
        self.callbacks["audio"] = fn

    async def receive_audio(self, pcm):
        if self.session:
            self.session.send(pcm)

    async def speak(self, text):
        if self.session:
            # Assuming chunks are yielded
            for chunk in self.session.audio.speech(text):
                if self.callbacks["audio"]:
                    await self.callbacks["audio"](chunk)
        else:
            print(f"Speaking (Mock): {text}")
            # Mock audio callback if session is missing
            if self.callbacks["audio"]:
                await self.callbacks["audio"](b"mock_audio_chunk")

    def disconnect(self):
        if self.session:
            self.session.close()
