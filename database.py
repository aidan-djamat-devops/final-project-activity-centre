import os
import sqlite3
from contextlib import closing
from datetime import datetime, timedelta, timezone

FOLDER = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.environ.get("DATABASE", os.path.join(FOLDER, "bookings.db"))
TAIPEI = timezone(timedelta(hours=8))

SAMPLE_BOOKINGS = [
    ("AC-4TN8Q", "weightlifting", 0, "18:00", 6, "Lin Wei", "lin.wei@example.com", "Confirmed"),
    ("AC-7K2P9", "tennis", 1, "10:00", 2, "Sara Chen", "sara.chen@example.com", "Confirmed"),
    ("AC-H3M5R", "basketball", 1, "16:00", 10, "Kevin Wu", "kevin.wu@example.com", "Confirmed"),
    ("AC-9XW4D", "cardio", 2, "09:00", 12, "Amy Lee", "amy.lee@example.com", "Confirmed"),
    ("AC-QB6T2", "tennis", 3, "19:00", 4, "Tom Huang", "tom.huang@example.com", "Cancelled"),
    ("AC-M8C3Y", "cardio", -1, "11:00", 5, "Mia Lin", "mia.lin@example.com", "Confirmed"),
]


def now():
    return datetime.now(TAIPEI).replace(tzinfo=None)


def connect():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return closing(connection)


def reset_database():
    today = now().date()
    with connect() as db:
        with open(os.path.join(FOLDER, "schema.sql"), encoding="utf-8") as file:
            db.executescript(file.read())
        for code, room, days, slot, people, name, email, status in SAMPLE_BOOKINGS:
            date = (today + timedelta(days=days)).isoformat()
            db.execute(
                "INSERT INTO bookings VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (code, room, date, slot, people, name, email, status),
            )
        db.commit()


if __name__ == "__main__":
    reset_database()
    print("The database was reset with sample data.")
