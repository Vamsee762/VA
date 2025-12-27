class TaskNode:
    def __init__(self, task_id, name, time=None, dependencies=None):
        self.task_id = task_id
        self.name = name
        self.time = time
        self.dependencies = dependencies or []
        self.completed = False

class TaskGraph:
    def __init__(self):
        self.tasks = {}

    def add_task(self, task_node):
        self.tasks[task_node.task_id] = task_node

    def get_task(self, task_id):
        return self.tasks.get(task_id)

    def mark_completed(self, task_id):
        task = self.get_task(task_id)
        if task:
            task.completed = True
