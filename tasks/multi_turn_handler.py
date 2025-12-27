class MultiTurnHandler:
    def __init__(self):
        self.pending_task = {}

    def start_task_creation(self, user_id):
        self.pending_task[user_id] = {"step": 0, "slots": {}}

    def is_started(self, user_id):
        return user_id in self.pending_task

    def update_slot(self, user_id, slot_name, value):
        if user_id not in self.pending_task:
            self.start_task_creation(user_id)
        self.pending_task[user_id]["slots"][slot_name] = value
        self.pending_task[user_id]["step"] += 1

    def is_complete(self, user_id):
        required_slots = ["task_name", "time"]
        return all(slot in self.pending_task[user_id]["slots"] for slot in required_slots)

    def finalize_task(self, user_id):
        slots = self.pending_task[user_id]["slots"]
        del self.pending_task[user_id]
        return slots
