class IntentClassifierTask:
    def classify(self, user_input):
        if isinstance(user_input, dict):
            user_input = user_input.get("text", "")
        text = str(user_input).lower()
        if "remind" in text or "reminder" in text:
            return "create_reminder"
        elif "change" in text or "update" in text:
            return "modify_task"
        elif "cancel" in text or "delete" in text:
            return "cancel_task"
        else:
            return "unknown"

