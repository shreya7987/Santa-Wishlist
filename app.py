from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os
import random

app = Flask(__name__)
app.secret_key = "santa-wishlist-christmas"

DATABASE = os.path.join(os.path.dirname(__file__), "wishlist.db")


# DATABASE CONNECTION
def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# CREATE DATABASE
def initialize_database():
    connection = get_db()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS gifts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL DEFAULT 0,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            most_wanted INTEGER DEFAULT 0
        )
    """)

    connection.commit()
    connection.close()


# HOME PAGE
@app.route("/")
def home():
    connection = get_db()

    category = request.args.get("category", "")
    priority = request.args.get("priority", "")
    sort = request.args.get("sort", "newest")
    search = request.args.get("search", "")

    query = "SELECT * FROM gifts WHERE 1=1"
    values = []

    if category:
        query += " AND category = ?"
        values.append(category)

    if priority:
        query += " AND priority = ?"
        values.append(priority)

    if search:
        query += " AND name LIKE ?"
        values.append("%" + search + "%")

    if sort == "price_low":
        query += " ORDER BY price ASC"
    elif sort == "price_high":
        query += " ORDER BY price DESC"
    elif sort == "wanted":
        query += " ORDER BY most_wanted DESC"
    else:
        query += " ORDER BY id DESC"

    gifts = connection.execute(query, values).fetchall()

    total = connection.execute(
        "SELECT SUM(price) FROM gifts"
    ).fetchone()[0] or 0

    count = connection.execute(
        "SELECT COUNT(*) FROM gifts"
    ).fetchone()[0]

    connection.close()

    return render_template(
        "index.html",
        gifts=gifts,
        total=total,
        count=count
    )


# ADD GIFT
@app.route("/add", methods=["POST"])
def add_gift():
    name = request.form.get("name", "").strip()
    category = request.form.get("category", "").strip()
    priority = request.form.get("priority", "").strip()

    try:
        price = float(request.form.get("price", 0))
        if price < 0:
            raise ValueError
    except ValueError:
        flash("Please enter a valid price.")
        return redirect(url_for("home"))

    if not name or not category or not priority:
        flash("Please complete all gift details.")
        return redirect(url_for("home"))

    connection = get_db()

    connection.execute("""
        INSERT INTO gifts (name, price, category, priority)
        VALUES (?, ?, ?, ?)
    """, (name, price, category, priority))

    connection.commit()
    connection.close()

    flash("Your gift has been added! 🎁")
    return redirect(url_for("home"))


# EDIT GIFT
@app.route("/edit/<int:gift_id>", methods=["GET", "POST"])
def edit_gift(gift_id):
    connection = get_db()

    gift = connection.execute(
        "SELECT * FROM gifts WHERE id = ?", (gift_id,)
    ).fetchone()

    if gift is None:
        connection.close()
        flash("Gift not found.")
        return redirect(url_for("home"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        category = request.form.get("category", "").strip()
        priority = request.form.get("priority", "").strip()

        try:
            price = float(request.form.get("price", 0))
            if price < 0:
                raise ValueError
        except ValueError:
            connection.close()
            flash("Please enter a valid price.")
            return redirect(url_for("edit_gift", gift_id=gift_id))

        if not name or not category or not priority:
            connection.close()
            flash("Please complete all gift details.")
            return redirect(url_for("edit_gift", gift_id=gift_id))

        connection.execute("""
            UPDATE gifts
            SET name=?, price=?, category=?, priority=?
            WHERE id=?
        """, (name, price, category, priority, gift_id))

        connection.commit()
        connection.close()

        flash("Gift updated successfully! ✨")
        return redirect(url_for("home"))

    connection.close()
    return render_template("edit.html", gift=gift)


# DELETE GIFT
@app.route("/delete/<int:gift_id>", methods=["POST"])
def delete_gift(gift_id):
    connection = get_db()

    connection.execute(
        "DELETE FROM gifts WHERE id=?", (gift_id,)
    )

    connection.commit()
    connection.close()

    flash("Gift removed from your wishlist.")
    return redirect(url_for("home"))


# MOST WANTED
@app.route("/favorite/<int:gift_id>", methods=["POST"])
def favorite(gift_id):
    connection = get_db()

    connection.execute("""
        UPDATE gifts
        SET most_wanted = CASE
            WHEN most_wanted = 1 THEN 0
            ELSE 1
        END
        WHERE id = ?
    """, (gift_id,))

    connection.commit()
    connection.close()

    return redirect(url_for("home"))


# SEND WISHLIST TO SANTA
@app.route("/send-to-santa", methods=["POST"])
def send_to_santa():
    connection = get_db()

    count = connection.execute(
        "SELECT COUNT(*) FROM gifts"
    ).fetchone()[0]

    connection.close()

    if count == 0:
        flash("🎅 Santa says: At least give me ONE gift idea!")
    else:
        messages = [
            "🎅 Wishlist received! Santa is checking his budget! 😂",
            "🛷 Your wishlist is on its way! Rudolph has started the engine!",
            "🎁 Santa says: That's quite a shopping list! I need extra elves!",
            "😂 Santa says: My accountant is going to have a busy Christmas!",
            "🎄 Wishlist received! Now please leave me some cookies!",
            "🦌 Rudolph says: I'm requesting overtime for this delivery!"
        ]

        flash(random.choice(messages))

    return redirect(url_for("home"))


# START APPLICATION
initialize_database()

if __name__ == "__main__":
    app.run(debug=True)