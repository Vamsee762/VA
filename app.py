import psycopg2
import os

from input_modules.text_input import get_text_input
from input_modules.voice_input import get_voice_input
from input_modules.image_input import get_image_caption

from core.fusion import fuse_inputs
from core.response_generator import generate_response

from output_modules.text_output import show_text
from output_modules.voice_output import speak_text

from nlu.nlu_pipeline import NLUPipeline
from tasks.multi_turn_handler import MultiTurnHandler

from tasks.db_manager import DBManager
from tasks.task_manager import TaskManager
from dotenv import load_dotenv


load_dotenv()


conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT")
)


db_manager = DBManager(conn)
task_manager = TaskManager(db_manager) 
task_manager.load_from_db(user_id=1)


nlu = NLUPipeline()
multi_turn = MultiTurnHandler()

def main():
    print("Multimodal Virtual Assistant with Task Management")

    user_id = 1  
    while True:
        print("\nInput Options:")
        print("1. Text Input")
        print("2. Voice Input")
        print("3. Image Input")
        print("4. Exit")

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

        elif choice == "4":
            print("Exiting...")
            break

        else:
            print("Invalid choice")
            continue

        fused_text = context.get("text", "") if isinstance(context, dict) else context
        nlu_output = nlu.process_input(fused_text, user_id)
        intent = nlu_output["intent"]
        slots = nlu_output.get("slots", {})

        if intent == "create_reminder":
            if not multi_turn.is_started(user_id):
                multi_turn.start_task_creation(user_id)

            for slot_name, value in slots.items():
                multi_turn.update_slot(user_id, slot_name, value)

            if multi_turn.is_complete(user_id):
                final_slots = multi_turn.finalize_task(user_id)
                response = task_manager.create_task(
                    final_slots["task_name"], final_slots["time"], user_id=user_id
                )
            else:
                missing = [s for s in ["task_name", "time"] if s not in slots]
                response = f"Please provide: {', '.join(missing)}"

        elif intent == "modify_task":
            task_id = 1
            new_name = slots.get("task_name", fused_text)
            response = task_manager.modify_task(task_id, task_name=new_name)

        elif intent == "cancel_task":
            task_id = 1
            response = task_manager.cancel_task(task_id)

        else:
            response = generate_response(context)

        show_text(response)
        speak_text(response)


if __name__ == "__main__":
    main()
