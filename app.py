from input_modules.text_input import get_text_input
from input_modules.voice_input import get_voice_input
from input_modules.image_input import get_image_caption

from core.fusion import fuse_inputs
from core.response_generator import generate_response

from output_modules.text_output import show_text
from output_modules.voice_output import speak_text

def main():
    print("Multimodal Virtual Assistant")
    print("1. Text Input")
    print("2. Voice Input")
    print("3. Image Input")

    choice = input("Choose input type: ")

    if choice == "1":
        text = get_text_input()
        context = fuse_inputs(text=text)

    elif choice == "2":
        text = get_voice_input()
        context = fuse_inputs(text=text)

    elif choice == "3":
        caption = get_image_caption()
        context = fuse_inputs(text=caption)

    else:
        print("Invalid choice")
        return

    response = generate_response(context)

    show_text(response)
    speak_text(response)

if __name__ == "__main__":
    main()
