from transformers import pipeline

def get_image_caption():
    captioner = pipeline("image-to-text", model="Salesforce/blip-image-captioning-base")
    image_path = input("Enter image path: ")
    result = captioner(image_path)
    caption = result[0]['generated_text']
    print("Image description:", caption)
    return caption
