from datetime import datetime
from core.intent_classifier import detect_intent

def generate_response(context):

    if isinstance(context, dict):
        text = context.get("text", "")
    else:
        text = context

    intent = detect_intent(text)


    if "image" in text or "picture" in text:
        return f"This image appears to show: {text}"

   
    if intent == "get_time":
        return f"The current time is {datetime.now().strftime('%H:%M:%S')}"

    elif intent == "get_date":
        return f"Today's date is {datetime.now().strftime('%Y-%m-%d')}"


    return f"You said: {text}"
