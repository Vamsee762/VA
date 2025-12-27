def detect_intent(text):
    text = text.lower()

    if "time" in text:
        return "get_time"
    elif "date" in text:
        return "get_date"
    elif "image" in text or "picture" in text:
        return "image_query"
    else:
        return "general_chat"
