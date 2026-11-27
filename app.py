from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("books.db")

def create_table():
    con = connect_db()
    con.execute("""
        CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    condition TEXT NOT NULL,
    seller TEXT NOT NULL DEFAULT 'Student')
    """)
    con.commit()
    count = con.execute(
        "SELECT COUNT(*) FROM books"
    ).fetchone()[0]
    if count == 0:
        sample_books = [
            ("Python Programming", 250, "Good"),
            ("Data Structures", 300, "Very Good"),
            ("Mathematics", 180, "Good")
        ]
        con.executemany(
            "INSERT INTO books (name, price, condition) VALUES (?, ?, ?)",
            sample_books
        )
        con.commit()
    columns = con.execute("PRAGMA table_info(books)").fetchall()
    column_names = [column[1] for column in columns]

    if "seller" not in column_names:
        con.execute(
            "ALTER TABLE books ADD COLUMN seller TEXT NOT NULL DEFAULT 'Student'"
        )
        con.commit()

    columns = con.execute("PRAGMA table_info(books)").fetchall()
    column_names = [column[1] for column in columns]

    if "seller" not in column_names:
        con.execute("ALTER TABLE books ADD COLUMN seller TEXT DEFAULT ''")
        con.commit()

    if "contact" not in column_names:
        con.execute("ALTER TABLE books ADD COLUMN contact TEXT DEFAULT ''")
        con.commit()
    con.close() 

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("bookName", "").strip()
        price = request.form.get("bookPrice", "")
        condition = request.form.get("bookCondition", "")
        seller= request.form.get("sellerName","").strip()
        contact= request.form.get("contactNumber","").strip()
        try:
            price = float(price)
        except ValueError:
            return "Please enter a valid price.", 400
        if not seller: return "please enter seller name.",400
        if not name or price <= 0:
            return "Please enter a valid book name and price.", 400
        if condition not in ["Good", "Very Good", "Like New"]:
            return "Please select a valid condition.", 400
        if not contact.isdigit() or len(contact)!=10:
            return " please enter a valid 10-digit contact number.", 400
        con = connect_db()
        con.execute(
            "INSERT INTO books (name, price, condition, seller, contact) VALUES (?, ?, ?,?,?)",
            (name, price, condition,seller, contact)
        )
        con.commit()
        con.close()
        return redirect("/")

    con = connect_db()

    books = con.execute(
        "SELECT * FROM books ORDER BY id DESC"
    ).fetchall()
    con.close()
    return render_template("index.html", books=books)

@app.route("/delete/<int:book_id>", methods=["POST"])
def delete_book(book_id):
    con = connect_db()
    con.execute("DELETE FROM books WHERE id = ?", (book_id,))
    con.commit()
    con.close()
    return redirect("/")

@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit_book(book_id):
    con = connect_db()
    if request.method == "POST":
        name = request.form.get("bookName", "").strip()
        price = request.form.get("bookPrice", "")
        condition = request.form.get("bookCondition", "")
        try:
            price = float(price)
        except ValueError:
            con.close()
            return "Please enter a valid price.", 400

        if not name or price <= 0 or condition not in ["Good", "Very Good", "Like New"]:
            con.close()
            return "Please enter valid book details.", 400
        con.execute(
            "UPDATE books SET name = ?, price = ?, condition = ? WHERE id = ?",
            (name, price, condition, book_id)
        )
        con.commit()
        con.close()
        return redirect("/")

    book = con.execute(
        "SELECT * FROM books WHERE id = ?", (book_id,)
    ).fetchone()
    con.close()
    if book is None:
        return "Book not found.", 404
    return render_template("edit.html", book=book)

if __name__ == "__main__":
    create_table()
    app.run(debug=True)