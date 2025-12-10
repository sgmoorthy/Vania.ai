import uvicorn
import os
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from twilio.rest import Client
from server.realtime_session import RealtimeSession
from server.twilio_stream import handle_twilio_stream
from agent.graph import graph

app = FastAPI()

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_root():
    with open("static/index.html") as f:
        return HTMLResponse(content=f.read())

@app.post("/media-stream")
async def stream(request: Request):
    # This endpoint seems to handle individual chunks via HTTP if user's design is accurate.
    # In a real WebSocket implementation, this would be @app.websocket("/media-stream").
    # Keeping strictly to user's design for now.
    
    agent = RealtimeSession()
    memory = {}
    current = graph.start

    # Define callbacks
    @agent.on_text
    async def handle_text(transcript):
        nonlocal current, memory

        node = graph.nodes[current]
        result = node(memory, {"transcript": transcript})

        await agent.speak(result["say"])

        if result.get("memory_updates"):
            memory.update(result["memory_updates"])

        if result["next"] is None:
            agent.disconnect()
        else:
            current = result["next"]

    return await handle_twilio_stream(request, agent)

@app.post("/call")
async def make_call(request: Request):
    data = await request.json()
    to_number = data.get("phone")
    
    if not to_number:
        return {"error": "Phone number required"}

    client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))
    
    domain = os.getenv("DOMAIN") # e.g. https://xyz.ngrok.io
    
    call = client.calls.create(
        url=f"{domain}/twiml", # URL that returns TwiML with <Stream>
        to=to_number,
        from_=os.getenv("TWILIO_PHONE_NUMBER")
    )
    
    return {"status": "initiated", "call_sid": call.sid}

@app.post("/twiml")
async def twiml_response():
    # Returns TwiML to connect the call to the media stream
    from twilio.twiml.voice_response import VoiceResponse, Connect, Stream
    
    response = VoiceResponse()
    connect = Connect()
    stream = Stream(url=f"wss://{os.getenv('DOMAIN').replace('https://', '')}/media-stream-ws") 
    # Note: I added a WS URL for standard practice, but user used HTTP POST logic in 'stream'.
    # I will stick to what creates a working agent. Realtime usually requires WS.
    # User's provided 'stream' endpoint logic is for HTTP requests? 
    # "await request.json()" implies HTTP.
    # I will render the TwiML to point to a WS endpoint. 
    # But I haven't implemented a WS endpoint yet because I followed the user's snippet.
    # I will add a WebSocket endpoint below to be robust.
    
    connect.append(stream)
    response.append(connect)
    return str(response)

# ... imports ...
from fastapi import FastAPI, Request, HTTPException
# ...

# Global Session Storage
SESSIONS = {}

# ... existing code ...

@app.get("/api/sessions")
async def get_sessions():
    """Return list of sessions sorted by recent first."""
    return sorted(
        [{"sid": k, "messages": len(v), "preview": v[-1]["text"] if v else "No messages"} for k, v in SESSIONS.items()],
        key=lambda x: x.get("timestamp", 0), reverse=True
    )

@app.get("/api/sessions/{call_sid}")
async def get_session_details(call_sid: str):
    if call_sid not in SESSIONS:
        raise HTTPException(status_code=404, detail="Session not found")
    return {"sid": call_sid, "transcript": SESSIONS[call_sid]}

# ... existing endpoints ...

# WebSocket Endpoint for Realtime
from fastapi import WebSocket, WebSocketDisconnect
import json
import time

@app.websocket("/media-stream-ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    agent = RealtimeSession()
    memory = {}
    current = graph.start
    call_sid = None
    
    # Define handler for transcript text
    @agent.on_text
    async def handle_text_ws(transcript):
        nonlocal current, memory, call_sid
        
        # Log User Message
        if call_sid:
            if call_sid not in SESSIONS: SESSIONS[call_sid] = []
            SESSIONS[call_sid].append({"role": "user", "text": transcript, "time": time.time()})

        node = graph.nodes[current]
        result = node(memory, {"transcript": transcript})
        
        # Log Agent Message
        if call_sid:
            SESSIONS[call_sid].append({"role": "agent", "text": result["say"], "time": time.time()})

        await agent.speak(result["say"])
        
        if result.get("memory_updates"):
            memory.update(result["memory_updates"])

        if result["next"] is None:
            agent.disconnect()
            await websocket.close()
        else:
            current = result["next"]

    try:
        while True:
            message = await websocket.receive_text()
            data = json.loads(message)
            
            if data['event'] == 'start':
                call_sid = data['start']['callSid']
                print(f"Call Started: {call_sid}")
                SESSIONS[call_sid] = []
            
            elif data['event'] == 'media':
                 if 'payload' in data['media']:
                     pcm = base64.b64decode(data['media']['payload'])
                     await agent.receive_audio(pcm)
                     
    except (WebSocketDisconnect, Exception) as e:
        print(f"WebSocket closed: {e}")
        if agent: agent.disconnect()


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3000)
