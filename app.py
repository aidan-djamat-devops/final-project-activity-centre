import os

from flask import Flask, abort, jsonify, redirect, render_template, request, url_for

from bookings import (
    create_booking,
    find_booking,
    get_rooms,
    get_slots,
    parse_date,
    slot_label,
)
from database import DATABASE, now, reset_database

FIELDS = ["room", "date", "slot", "people", "name", "email"]

app = Flask(__name__)
app.add_template_filter(slot_label)

if not os.path.exists(DATABASE):
    reset_database()


@app.template_filter()
def long_date(text):
    day = parse_date(text)
    return f"{day:%A} {day.day} {day:%B %Y}"


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/rooms")
def rooms():
    return render_template("rooms.html", rooms=get_rooms())


@app.route("/book", methods=["GET", "POST"])
def book():
    form = {field: request.values.get(field, "").strip() for field in FIELDS}
    error = None

    if request.method == "POST":
        code, error = create_booking(form)
        if code:
            return redirect(url_for("confirmed", code=code))

    day = parse_date(form["date"])
    slots = get_slots(form["room"], day) if form["room"] and day else []
    return render_template(
        "book.html",
        form=form,
        rooms=get_rooms(),
        slots=slots,
        today=now().date().isoformat(),
        error=error,
    )


@app.route("/slots")
def slots():
    day = parse_date(request.args.get("date", ""))
    if day is None:
        return jsonify([])
    return jsonify(get_slots(request.args.get("room", ""), day))


@app.route("/confirmed/<code>")
def confirmed(code):
    booking = find_booking(code)
    if booking is None:
        abort(404)
    return render_template("confirmed.html", booking=booking)


@app.route("/manage")
def manage():
    code = request.args.get("code", "").strip()
    booking = error = None

    if "code" in request.args:
        booking = find_booking(code)
        if not code:
            error = "Please enter your booking code."
        elif booking is None:
            error = f'No booking found with the code "{code}". Please check it and try again.'

    return render_template("manage.html", code=code, booking=booking, error=error)


@app.errorhandler(404)
def not_found(error):
    return render_template("not_found.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
