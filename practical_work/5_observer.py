"""
TP 6 - Practical Work 3.7.5: Behavioral Observer Pattern (Book pp. 89-90)

Includes:
- Q1: Department website notification system where students register for new posts
- Q2: Calendar system where users sign up to receive event reminders
"""

from abc import ABC, abstractmethod


# --- Base Observer Interfaces (Book pp. 89-90) ---
class Observer(ABC):
    @abstractmethod
    def update(self, message: str) -> None:
        pass


class Subject:
    def __init__(self):
        self._observers: list[Observer] = []

    def attach(self, observer: Observer) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: Observer) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, message: str) -> None:
        for observer in self._observers:
            observer.update(message)


# --- Q1: Department Site Post Notifications ---
class DepartmentWebsite(Subject):
    def __init__(self, department_name: str):
        super().__init__()
        self.department_name = department_name
        self.posts: list[str] = []

    def publish_post(self, title: str) -> None:
        self.posts.append(title)
        print(f"\n[{self.department_name} Site] New post published: '{title}'")
        self.notify(f"New post on {self.department_name} site: {title}")


class StudentSubscriber(Observer):
    def __init__(self, name: str):
        self.name = name

    def update(self, message: str) -> None:
        print(f"  -> Student {self.name} notified: {message}")


# --- Q2: Calendar Reminder Notifications ---
class Calendar(Subject):
    def __init__(self, name: str):
        super().__init__()
        self.name = name
        self.events: list[tuple[str, str]] = []

    def add_event(self, title: str, date_time: str) -> None:
        self.events.append((title, date_time))
        print(f"\n[{self.name}] Scheduled event: '{title}' at {date_time}")

    def trigger_reminder(self, title: str, date_time: str) -> None:
        print(f"\n[{self.name}] Triggering reminder for '{title}' ({date_time})")
        self.notify(f"REMINDER: '{title}' starts at {date_time}")


class CalendarUser(Observer):
    def __init__(self, username: str):
        self.username = username

    def update(self, message: str) -> None:
        print(f"  -> User @{self.username} received: {message}")


if __name__ == "__main__":
    print("=== Q1: Department Website Notifications ===")
    cs_site = DepartmentWebsite("Computer Science")
    s1 = StudentSubscriber("Wafa")
    s2 = StudentSubscriber("Amine")

    cs_site.attach(s1)
    cs_site.attach(s2)
    cs_site.publish_post("TP 6 Submission Deadline Extended")

    cs_site.detach(s2)
    cs_site.publish_post("Master GSI Exam Timetable Posted")

    print("\n=== Q2: Calendar Reminders ===")
    cal = Calendar("Master GSI Calendar")
    u1 = CalendarUser("wafa")
    u2 = CalendarUser("sara")

    cal.attach(u1)
    cal.attach(u2)
    cal.add_event("MTI Design Patterns Defense", "2026-12-15 09:00")
    cal.trigger_reminder("MTI Design Patterns Defense", "2026-12-15 09:00")
