from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

DATABASE = "inventory.db"


# -----------------------------
# Database Connection
# -----------------------------
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# -----------------------------
# Create Table Automatically
# -----------------------------
def create_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            quantity INTEGER NOT NULL,
            supplier TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


create_table()


# -----------------------------
# Home Page
# -----------------------------
@app.route("/")
def index():
    conn = get_db_connection()
    products = conn.execute(
        "SELECT * FROM products ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return render_template("index.html", products=products)


# -----------------------------
# Add Product
# -----------------------------
@app.route("/add", methods=["GET", "POST"])
def add_product():

    if request.method == "POST":

        product_name = request.form["product_name"]
        category = request.form["category"]
        price = request.form["price"]
        quantity = request.form["quantity"]
        supplier = request.form["supplier"]

        conn = get_db_connection()

        conn.execute("""
            INSERT INTO products
            (product_name, category, price, quantity, supplier)
            VALUES (?, ?, ?, ?, ?)
        """, (
            product_name,
            category,
            price,
            quantity,
            supplier
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    return render_template("add_product.html")


# -----------------------------
# Edit Product
# -----------------------------
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_product(id):

    conn = get_db_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id=?",
        (id,)
    ).fetchone()

    if request.method == "POST":

        product_name = request.form["product_name"]
        category = request.form["category"]
        price = request.form["price"]
        quantity = request.form["quantity"]
        supplier = request.form["supplier"]

        conn.execute("""
            UPDATE products
            SET
                product_name=?,
                category=?,
                price=?,
                quantity=?,
                supplier=?
            WHERE id=?
        """, (
            product_name,
            category,
            price,
            quantity,
            supplier,
            id
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    conn.close()

    return render_template(
        "edit_product.html",
        product=product
    )


# -----------------------------
# Delete Product
# -----------------------------
@app.route("/delete/<int:id>")
def delete_product(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM products WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# -----------------------------
# Search Products
# -----------------------------
@app.route("/search", methods=["GET", "POST"])
def search():

    products = []

    if request.method == "POST":

        keyword = request.form["keyword"]

        conn = get_db_connection()

        products = conn.execute("""
            SELECT * FROM products
            WHERE
            product_name LIKE ?
            OR category LIKE ?
        """, (
            f"%{keyword}%",
            f"%{keyword}%"
        )).fetchall()

        conn.close()

    return render_template(
        "search.html",
        products=products
    )


# -----------------------------
# Increase Stock
# -----------------------------
@app.route("/increase/<int:id>")
def increase_stock(id):

    conn = get_db_connection()

    conn.execute("""
        UPDATE products
        SET quantity = quantity + 1
        WHERE id=?
    """, (id,))

    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# -----------------------------
# Decrease Stock
# -----------------------------
@app.route("/decrease/<int:id>")
def decrease_stock(id):

    conn = get_db_connection()

    conn.execute("""
        UPDATE products
        SET quantity =
            CASE
                WHEN quantity > 0
                THEN quantity - 1
                ELSE 0
            END
        WHERE id=?
    """, (id,))

    conn.commit()
    conn.close()

    return redirect(url_for("index"))



# -----------------------------
# Dashboard
# -----------------------------
@app.route("/dashboard")
def dashboard():

    conn = get_db_connection()

    total_products = conn.execute(
        "SELECT COUNT(*) FROM products"
    ).fetchone()[0]

    total_stock = conn.execute(
        "SELECT SUM(quantity) FROM products"
    ).fetchone()[0]

    low_stock = conn.execute(
        "SELECT COUNT(*) FROM products WHERE quantity < 5"
    ).fetchone()[0]

    out_of_stock = conn.execute(
        "SELECT COUNT(*) FROM products WHERE quantity = 0"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "dashboard.html",
        total_products=total_products,
        total_stock=total_stock if total_stock else 0,
        low_stock=low_stock,
        out_of_stock=out_of_stock
    )


# -----------------------------
# Run App
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)