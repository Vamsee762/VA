from tasks.task_graph import TaskNode, TaskGraph
from tasks.db_manager import DBManager

class TaskManager:
    def __init__(self, db_manager: DBManager):
        self.graph = TaskGraph()
        self.db = db_manager
        self.next_task_id = 1

    def load_from_db(self, user_id):
        rows = self.db.load_tasks(user_id)
        for r in rows:
            task = TaskNode(
                task_id=int(r["id"]),  
                name=r["task_name"],
                time=r.get("time"),
                dependencies=r.get("dependencies")  
            )
            self.graph.add_task(task)
            self.next_task_id = max(self.next_task_id, task.task_id + 1)  

    def create_task(self, task_name, time=None, dependencies=None, user_id=1, duration=None):
        task_id = self.next_task_id
        task = TaskNode(task_id, task_name, time, dependencies)

        self.graph.add_task(task)
        self.db.add_task(user_id, task_name, time, duration)

        self.next_task_id += 1
        return f"Task '{task_name}' created with ID {task_id}."

    def modify_task(self, task_id, task_name=None, time=None, user_id=1, duration=None):
        task = self.graph.get_task(task_id)
        if not task:
            return f"Task ID {task_id} not found."

        if task_name:
            task.name = task_name
        if time:
            task.time = time

        self.db.update_task(user_id, task_id, task.name, task.time, duration)
        return f"Task ID {task_id} updated."

    def cancel_task(self, task_id, user_id=1):
        task = self.graph.get_task(task_id)
        if not task:
            return f"Task ID {task_id} not found."

        del self.graph.tasks[task_id]
        self.db.delete_task(user_id, task_id)
        return f"Task ID {task_id} canceled."
