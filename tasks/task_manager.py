from tasks.task_graph import TaskNode, TaskGraph

class TaskManager:
    def __init__(self):
        self.graph = TaskGraph()
        self.next_task_id = 1

    def create_task(self, task_name, time=None, dependencies=None):
        task_id = self.next_task_id
        task = TaskNode(task_id, task_name, time, dependencies)
        self.graph.add_task(task)
        self.next_task_id += 1
        return f"Task '{task_name}' created with ID {task_id}."

    def modify_task(self, task_id, task_name=None, time=None):
        task = self.graph.get_task(task_id)
        if not task:
            return f"Task ID {task_id} not found."
        if task_name:
            task.name = task_name
        if time:
            task.time = time
        return f"Task ID {task_id} updated."

    def cancel_task(self, task_id):
        task = self.graph.get_task(task_id)
        if not task:
            return f"Task ID {task_id} not found."
        del self.graph.tasks[task_id]
        return f"Task ID {task_id} canceled."
