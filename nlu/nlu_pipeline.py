import re
from nlu.intent_classifier_task import IntentClassifierTask
from nlu.temporal_extractor import TemporalExtractor
from nlu.dialogue_state_tracker import DialogueStateTracker

class NLUPipeline:
    def __init__(self):
        self.intent_classifier = IntentClassifierTask()
        self.temporal_extractor = TemporalExtractor()
        self.dialogue_tracker = DialogueStateTracker()

    def process_input(self, user_input, user_id):
        intent = self.intent_classifier.classify(user_input)
        state = self.dialogue_tracker.get_state(user_id)

        slots = {}
        if intent == "create_reminder":
           
            time = self.temporal_extractor.extract(user_input)

            
            task_name = re.sub(r"(?i)remind me to", "", user_input)
           
            if time:
                time_str = str(time) 
                task_name = task_name.replace(time_str, "")
            task_name = task_name.strip()

           
            slots["task_name"] = task_name
            slots["time"] = time

      
            self.dialogue_tracker.update_state(user_id, "task_name", task_name)
            self.dialogue_tracker.update_state(user_id, "time", time)

        return {"intent": intent, "slots": slots, "state": state}

