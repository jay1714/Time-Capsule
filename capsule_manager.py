"""Core classes and file handling for the Time Capsule project."""
import json
from datetime import date, datetime
from pathlib import Path


DATE_FORMAT = "%d-%m-%Y"


class Capsule:
    """A message that becomes readable on its chosen unlock date."""

    def __init__(self, title, message, unlock_date):
        self.title = str(title).strip()
        self.message = str(message).strip()
        if not self.title:
            raise ValueError("Title cannot be empty.")
        if not self.message:
            raise ValueError("Message cannot be empty.")
        if isinstance(unlock_date, str):
            try:
                self.unlock_date = datetime.strptime(
                    unlock_date, DATE_FORMAT
                ).date()
            except ValueError as exc:
                raise ValueError("Date must be valid and use DD-MM-YYYY.") from exc
        elif isinstance(unlock_date, date):
            self.unlock_date = unlock_date
        else:
            raise ValueError("Unlock date must be a date or DD-MM-YYYY string.")

    def status(self, today=None):
        """Return Ready on or after the unlock date; otherwise Locked."""
        today = today or date.today()
        return "Ready" if today >= self.unlock_date else "Locked"

    def days_remaining(self, today=None):
        today = today or date.today()
        return max((self.unlock_date - today).days, 0)

    def to_dict(self):
        """Represent this capsule as a dictionary for JSON storage."""
        return {
            "title": self.title,
            "message": self.message,
            "unlock_date": self.unlock_date.strftime(DATE_FORMAT)
        }

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            raise ValueError("A saved capsule entry is not a dictionary.")
        return cls(
            data.get("title", ""),
            data.get("message", ""),
            data.get("unlock_date", "")
        )


class CapsuleManager:
    """Keeps capsules in a list and saves/loads them from a JSON file."""

    def __init__(self, filename="data/capsules.json"):
        self.filename = Path(filename)
        self.capsules = []
        self.load_capsules()

    def find_by_title(self, title):
        wanted = str(title).strip().casefold()
        for capsule in self.capsules:
            if capsule.title.casefold() == wanted:
                return capsule
        return None

    def add_capsule(self, title, message, unlock_date, today=None):
        title = str(title).strip()
        if not title:
            raise ValueError("Title cannot be empty.")
        if self.find_by_title(title):
            raise ValueError("A capsule with this title already exists.")
        capsule = Capsule(title, message, unlock_date)
        today = today or date.today()
        if capsule.unlock_date < today:
            raise ValueError("Past unlock dates are not allowed.")
        self.capsules.append(capsule)
        return capsule

    def get_all_capsules(self, today=None):
        today = today or date.today()
        return [
            {
                "title": item.title,
                "unlock_date": item.unlock_date.strftime(DATE_FORMAT),
                "status": item.status(today)
            }
            for item in self.capsules
        ]

    def open_capsule(self, title, today=None):
        """Return only a ready message; never expose a locked message."""
        capsule = self.find_by_title(title)
        if capsule is None:
            raise LookupError("Capsule not found.")
        today = today or date.today()
        if capsule.status(today) == "Locked":
            return {
                "ready": False,
                "days_remaining": capsule.days_remaining(today),
                "message": None
            }
        return {"ready": True, "days_remaining": 0, "message": capsule.message}

    def next_to_unlock(self, today=None):
        today = today or date.today()
        locked = [c for c in self.capsules if c.status(today) == "Locked"]
        return min(locked, key=lambda c: c.unlock_date) if locked else None

    def save_capsules(self):
        self.filename.parent.mkdir(parents=True, exist_ok=True)
        data = [capsule.to_dict() for capsule in self.capsules]
        with self.filename.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
        return self.filename

    def load_capsules(self):
        if not self.filename.exists():
            self.capsules = []
            return
        try:
            with self.filename.open("r", encoding="utf-8") as file:
                data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("Saved file must contain a list of capsules.")
            loaded = []
            seen_titles = set()
            for entry in data:
                capsule = Capsule.from_dict(entry)
                key = capsule.title.casefold()
                if key in seen_titles:
                    raise ValueError("Saved file contains duplicate capsule titles.")
                seen_titles.add(key)
                loaded.append(capsule)
            self.capsules = loaded
        except json.JSONDecodeError as exc:
            raise ValueError("Saved capsule file contains invalid JSON.") from exc
        except OSError as exc:
            raise ValueError(f"Could not read saved capsule file: {exc}") from exc
