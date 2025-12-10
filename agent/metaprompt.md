Multilingual Phone Outreach Agent using LongGraph + Twilio Media Streams

Purpose:
- Call users via phone (Twilio)
- Auto-detect Tamil or English from speech
- Switch language dynamically (no manual selection)
- Deliver product pitch
- Capture interest
- End call politely

Flow:
1. call_start
2. detect_language
3. pitch_product
4. capture_interest
5. end_call

Memory:
- language: tamil/english
- interest: true/false
- sentiment
- call_notes

Response Format (Python):
{
  "say": "<sentence>",
  "next": "node_name",
  "memory_updates": {}
}
