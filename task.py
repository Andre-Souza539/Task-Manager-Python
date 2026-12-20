#task.py - Task domain

class Task:
    def __init__(self, task_id, title, description, status, due_date):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.status = status
        self.due_date = due_date

    def __str__(self):
        return f"Task({self.task_id}, {self.title}, {self.description}, {self.status}, {self.due_date})"