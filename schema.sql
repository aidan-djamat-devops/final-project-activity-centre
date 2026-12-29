DROP TABLE IF EXISTS bookings;
DROP TABLE IF EXISTS rooms;

CREATE TABLE rooms (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    max_people INTEGER NOT NULL,
    icon TEXT NOT NULL,
    is_open INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE bookings (
    code TEXT PRIMARY KEY,
    room_id TEXT NOT NULL REFERENCES rooms (id),
    date TEXT NOT NULL,
    slot TEXT NOT NULL,
    people INTEGER NOT NULL,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Confirmed'
);

CREATE UNIQUE INDEX one_booking_per_slot
ON bookings (room_id, date, slot)
WHERE status = 'Confirmed';

INSERT INTO rooms (id, name, max_people, icon) VALUES
    ('weightlifting', 'Weightlifting room', 15, 'fa-heartbeat'),
    ('cardio', 'Cardio room', 20, 'fa-bicycle'),
    ('tennis', 'Tennis court', 4, 'fa-circle-o'),
    ('basketball', 'Basketball court', 10, 'fa-dribbble');
