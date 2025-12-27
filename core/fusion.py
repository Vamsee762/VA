def fuse_inputs(text=None, voice=None, image_caption=None):
    combined_text = ""
    if text:
        combined_text += text + " "
    if voice:
        combined_text += voice + " "
    if image_caption:
        combined_text += image_caption + " "
    return {"text": combined_text.strip()}  
