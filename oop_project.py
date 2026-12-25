
from abc import ABC, abstractmethod


# Abstraction
class Notification(ABC):

    @abstractmethod
    def send(self, message):
        pass


# Inheritance and Polymorphism
class EmailNotification(Notification):

    def send(self, message):
        print(f"Email Notification: {message}")


class SMSNotification(Notification):

    def send(self, message):
        print(f"SMS Notification: {message}")


# Encapsulation
class User:

    def __init__(self, name, email):
        self.__name = name
        self.__email = email

    @property
    def name(self):
        return self.__name

    @property
    def email(self):
        return self.__email


# Composition
class Task:

    def __init__(self, title, assigned_user):
        self.title = title
        self.assigned_user = assigned_user
        self.completed = False

    def mark_completed(self):
        self.completed = True

    def display(self):
        status = "Completed" if self.completed else "Pending"
        print(f"Task: {self.title}")
        print(f"Assigned To: {self.assigned_user.name}")
        print(f"Status: {status}")


# Service class
class TaskManager:

    def __init__(self, notification):
        self.tasks = []
        self.notification = notification

    def add_task(self, task):
        self.tasks.append(task)
        self.notification.send(
            f"New task assigned: {task.title}"
        )

    def show_tasks(self):
        for task in self.tasks:
            task.display()


# Main Application
if __name__ == "__main__":

    user = User("Suraj", "suraj@example.com")

    email_service = EmailNotification()
    manager = TaskManager(email_service)

    task1 = Task("Build OOP Project", user)
    task2 = Task("Upload Project to GitHub", user)

    manager.add_task(task1)
    manager.add_task(task2)

    task1.mark_completed()

    print("\n--- TASK REPORT ---")
    manager.show_tasks()

    print("\n--- POLYMORPHISM DEMO ---")

    notifications = [
        EmailNotification(),
        SMSNotification()
    ]

    for notification in notifications:
        notification.send("Your task status has been updated.")
