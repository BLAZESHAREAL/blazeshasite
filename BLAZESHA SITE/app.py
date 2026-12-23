from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/comments", methods=["GET", "POST"])
def comments():
    if request.method == "POST":
        name = request.form["name"]
        comment = request.form["comment"]

        connection = sqlite3.connect("comments.db")
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO comments (name, comment) VALUES (?, ?)",
            (name, comment)
        )

        connection.commit()
        connection.close()

        return redirect("/comments")

    connection = sqlite3.connect("comments.db")
    cursor = connection.cursor()

    cursor.execute("SELECT name, comment FROM comments ORDER BY id DESC")
    comments_list = cursor.fetchall()

    connection.close()

    return render_template("comments.html", comments=comments_list)


if __name__ == "__main__":
    connection = sqlite3.connect("comments.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            comment TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    app.run(debug=True)