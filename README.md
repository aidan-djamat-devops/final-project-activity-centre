# Activity Centre Room Booking System

Web Programming final project by Aidan, Jason and Jerrel.

Visitors book a sports room without an account and get a unique code, like `AC-7K2P9`.
With that code they can look up their booking later.

Made with Python, Flask, SQLite, HTML, CSS, JavaScript and Bootstrap 4.

## Run the website

```
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. The database is created automatically the first time, with four rooms
and six sample bookings.

To go back to the sample data, run `python database.py`. This deletes all other bookings.

## Files

| File | What it does |
|---|---|
| `app.py` | The pages of the website |
| `bookings.py` | The booking rules and booking codes |
| `database.py` | The database connection and sample data |
| `schema.sql` | The database tables |
| `templates/` | The HTML pages |
| `static/` | The CSS and JavaScript |

## Planned for the final version

- Change or cancel a booking with the code
- Admin pages: login, dashboard, bookings and rooms
