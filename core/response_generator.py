def generate_response(context):
    text = context["semantic_context"]

    if "image" in text or "picture" in text:
        return f"This image appears to show: {text}"

    return f"You said: {text}"
