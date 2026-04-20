from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

# Connect MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",   #  put your MySQL password here
    database="inventory_db"
)

cursor = db.cursor(dictionary=True)

# Home test
@app.route('/')
def home():
    return "Backend Running "

#  Add Product
@app.route('/add', methods=['POST'])
def add_product():
    data = request.json

    cursor.execute(
        "INSERT INTO products (name, quantity, price, expiry_date) VALUES (%s,%s,%s,%s)",
        (data['name'], data['quantity'], data['price'], data['expiry_date'])
    )

    db.commit()
    return jsonify({"message": "Added"})

#  Get Products
@app.route('/products', methods=['GET'])
def get_products():
    cursor.execute("SELECT * FROM products")
    return jsonify(cursor.fetchall())

#  Delete Product
@app.route('/delete/<int:id>', methods=['DELETE'])
def delete_product(id):
    cursor.execute("DELETE FROM products WHERE id=%s", (id,))
    db.commit()
    return jsonify({"message": "Deleted"})

# Run server
if __name__ == '__main__':
    app.run(debug=True)