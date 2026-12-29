# Prototype progress

Our prototype is a working website made with Flask, HTML, CSS and JavaScript. The rooms and bookings are
saved in an SQLite database on the server, and the server checks all booking rules.

These features already work in our prototype:

- Visitors can view the four rooms and the maximum number of people for each room.
- Visitors can book a room by filling in the booking form. Taken time slots are shown as unavailable.
- The website checks the booking rules (no double booking, not too many people, no past times, the room must be open) and shows a message if something is wrong.
- After booking, visitors receive a unique booking code, with a button to copy it.
- Visitors can enter the code on Manage my booking to view their booking.

Changing and cancelling a booking and the admin pages are planned for the final version.
