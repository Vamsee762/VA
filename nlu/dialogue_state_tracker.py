class DialogueStateTracker:
    def __init__(self):
        self.states = {}

    def get_state(self, user_id):
        if user_id not in self.states:
            self.states[user_id] = {}
        return self.states[user_id]

    def update_state(self, user_id, slot_name, value):
        state = self.get_state(user_id)
        state[slot_name] = value
