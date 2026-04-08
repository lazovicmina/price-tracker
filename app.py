from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Kreiranje baze (ukoliko ne postoji)


def create_db():
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            price REAL
        )
    """)

    conn.commit()
    conn.close()


create_db()


# HOME (dodavanje i prikaz)
@app.route("/", methods=["GET", "POST"])
def home():
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        price = request.form["price"]

        cursor.execute(
            "INSERT INTO products (name, price) VALUES (?, ?)",
            (name, price)
        )
        conn.commit()

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    conn.close()

    return render_template("index.html", products=products)


# DELETE
@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM products WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)


"""from flask import Flask, render_template, request
from flask import redirect
import sqlite3
from database import create_db   # dodato

app = Flask(__name__)

create_db()  # dodato


@app.route("/", methods=["GET", "POST"])
def home():
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        price = request.form["price"]

        cursor.execute(
            "INSERT INTO products (name, price) VALUES (?, ?)", (name, price)
        )
        conn.commit()

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    conn.close()

    return render_template("index.html", products=products)


if __name__ == "__main__":
    app.run(debug=True)"""
