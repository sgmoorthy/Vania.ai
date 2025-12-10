from longgraph import LongGraph
from agent.nodes.call_start import call_start
from agent.nodes.detect_language import detect_language
from agent.nodes.pitch_product import pitch_product
from agent.nodes.capture_interest import capture_interest
from agent.nodes.end_call import end_call

graph = LongGraph(
    start="call_start",
    nodes={
        "call_start": call_start,
        "detect_language": detect_language,
        "pitch_product": pitch_product,
        "capture_interest": capture_interest,
        "end_call": end_call
    }
)
