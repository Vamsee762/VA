from datetime import datetime
from core.intent_classifier import detect_intent
def generate_response(context):
    text = context["semantic_context"]

    if "image" in text or "picture" in text:
        return f"This image appears to show: {text}"

    return f"You said: {text}"

def generate_response(context):
    text = context["semantic_context"]
    intent = detect_intent(text)

    if intent == "get_time":
        return f"The current time is {datetime.now().strftime('%H:%M:%S')}"

    elif intent == "get_date":
        return f"Today's date is {datetime.now().strftime('%Y-%m-%d')}"

    else:
        return f"You said: {text}"