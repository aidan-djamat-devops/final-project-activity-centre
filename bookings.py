import re
import secrets
import sqlite3
from datetime import date, datetime

from database import connect, now

SLOTS = [f"{hour:02d}:00" for hour in range(9, 21)]
CODE_CHARACTERS = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
EMAIL_PATTERN = r"[^\s@]+@[^\s@]+\.[^\s@]+"


def slot_label(slot):
    return f"{slot} - {int(slot[:2]) + 1:02d}:00"


def parse_date(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def is_past(day, slot):
    return datetime.fromisoformat(f"{day.isoformat()}T{slot}") <= now()


def get_rooms():
    with connect() as db:
        return db.execute("SELECT * FROM rooms ORDER BY rowid").fetchall()


def get_room(room_id):
    with connect() as db:
        return db.execute("SELECT * FROM rooms WHERE id = ?", (room_id,)).fetchone()


def find_booking(code):
    with connect() as db:
        return db.execute(
            """
            SELECT bookings.*, rooms.name AS room_name
            FROM bookings
            JOIN rooms ON rooms.id = bookings.room_id
            WHERE bookings.code = ?
            """,
            (code.strip().upper(),),
        ).fetchone()


def get_taken_slots(room_id, day):
    with connect() as db:
        rows = db.execute(
            """
            SELECT slot FROM bookings
            WHERE room_id = ? AND date = ? AND status = 'Confirmed'
            """,
            (room_id, day.isoformat()),
        ).fetchall()
    return {row["slot"] for row in rows}


def get_slots(room_id, day):
    taken = get_taken_slots(room_id, day)
    slots = []
    for slot in SLOTS:
        state = "free"
        if slot in taken:
            state = "taken"
        elif is_past(day, slot):
            state = "past"
        slots.append({"value": slot, "label": slot_label(slot), "state": state})
    return slots


def create_code():
    while True:
        code = "AC-" + "".join(secrets.choice(CODE_CHARACTERS) for _ in range(5))
        if find_booking(code) is None:
            return code


def taken_message(room, slot):
    return (
        f"The {room['name']} is already booked on this date at {slot_label(slot)}. "
        "Please choose another time."
    )


def check_booking(form):
    room = get_room(form["room"])
    day = parse_date(form["date"])
    slot = form["slot"]

    if room is None:
        return "Please choose a room."
    if not room["is_open"]:
        return f"The {room['name']} is closed at the moment. Please choose another room."
    if day is None:
        return "Please choose a date."
    if slot not in SLOTS:
        return "Please choose a time slot."
    if is_past(day, slot):
        return "This time is in the past. Please choose a later date or time."
    if slot in get_taken_slots(room["id"], day):
        return taken_message(room, slot)
    if not re.fullmatch(r"[0-9]{1,4}", form["people"]) or int(form["people"]) < 1:
        return "The number of people must be a whole number of at least 1."
    if int(form["people"]) > room["max_people"]:
        return f"The {room['name']} allows at most {room['max_people']} people."
    if not form["name"]:
        return "Please enter your name."
    if not re.fullmatch(EMAIL_PATTERN, form["email"]):
        return "Please enter a valid email address."
    return None


def create_booking(form):
    error = check_booking(form)
    if error:
        return None, error

    code = create_code()
    try:
        with connect() as db:
            db.execute(
                """
                INSERT INTO bookings (code, room_id, date, slot, people, name, email)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    code,
                    form["room"],
                    parse_date(form["date"]).isoformat(),
                    form["slot"],
                    int(form["people"]),
                    form["name"],
                    form["email"],
                ),
            )
            db.commit()
    except sqlite3.IntegrityError:
        return None, taken_message(get_room(form["room"]), form["slot"])
    return code, None
