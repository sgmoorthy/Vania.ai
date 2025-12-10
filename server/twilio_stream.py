import base64
from fastapi import Request

async def handle_twilio_stream(request: Request, agent_session):
    # Twilio Media Streams are usually WebSocket, but user requested HTTP-based 'media' event handling in the provided snippet.
    # If this is for WebSocket, it should be an endpoint that accepts WebSocket.
    # However, I will stick to the logic provided: receives JSON, decodes payload.
    # This implies a polling or HTTP callback mechanism which is unusual for realtime media streams (usually WS).
    # But I will implement logic as requested.
    
    # Correction: If it IS a websocket text frame, we might need a different handler. 
    # But let's assume this function handles a single event payload from somewhere.
    
    data = await request.json()
    
    # Check for 'event' property
    if data.get("event") == "media":
        if "payload" in data["media"]:
            pcm = base64.b64decode(data["media"]["payload"])
            await agent_session.receive_audio(pcm)

    return {"status": "ok"}
