
from flask import Flask, render_template, request, jsonify
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )



@app.route("/")
def home():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Menu")
    menu_items = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("index.html", menu_items=menu_items)


@app.route("/test-db")
def test_db():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        cursor.close()
        connection.close()
        return {"status": "Connected to MySQL!", "tables": [table[0] for table in tables]}
    except Exception as e:
        return {"status": "Connection failed", "error": str(e)}, 500

from flask import request, jsonify

@app.route("/place-order", methods=["POST"])
def place_order():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid order data"}), 400

    name = data.get("name", "").strip()
    phone = data.get("phone", "").strip()
    address = data.get("address", "").strip()
    food = data.get("food", "").strip()

    try:
        quantity = int(data.get("quantity", 1))
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid quantity"}), 400

    if not name or not phone or not address or not food or quantity < 1:
        return jsonify({"error": "Please fill all fields correctly"}), 400

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT item_id, price FROM Menu WHERE item_name = %s",
            (food,)
        )
        item = cursor.fetchone()

        if item is None:
            return jsonify({"error": "Food item not found"}), 404

        item_id, price = item
        total = float(price) * quantity

        cursor.execute(
            "INSERT INTO Customers (name, phone, address) VALUES (%s, %s, %s)",
            (name, phone, address)
        )
        customer_id = cursor.lastrowid

        cursor.execute(
    """INSERT INTO Orders
       (customer_id, item_id, quantity, total_amount, status)
       VALUES (%s, %s, %s, %s, %s)""",
    (customer_id, item_id, quantity, total, "Pending")
)

        connection.commit()
        order_id = cursor.lastrowid
        
        return jsonify({
            "message": "Order placed successfully!",
            "order_id": order_id,
            "total": total
        }), 201

        

    except Exception:
        connection.rollback()
        app.logger.exception("Failed to save order")
        return jsonify({"error": "Could not save your order. Please try again."}), 500

    finally:
        cursor.close()
        connection.close()


@app.route("/track-order/<int:order_id>")
def track_order(order_id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                o.order_id,
                o.status,
                o.delivery_status,
                o.quantity,
                o.total_amount,
                m.item_name,
                d.name AS delivery_partner,
                d.phone AS partner_phone
            FROM Orders o
            JOIN Menu m ON o.item_id = m.item_id
            LEFT JOIN DeliveryPartner d
                ON o.delivery_partner_id = d.partner_id
            WHERE o.order_id = %s
        """, (order_id,))

        order = cursor.fetchone()

        if order is None:
            return jsonify({"error": "Order not found"}), 404

        return jsonify(order)

    except Exception:
        app.logger.exception("Failed to track order")
        return jsonify({"error": "Could not retrieve order status"}), 500

    finally:
        cursor.close()
        connection.close()

@app.route("/assign-delivery-partner", methods=["POST"])
def assign_delivery_partner():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid request data"}), 400

    try:
        order_id = int(data.get("order_id"))
        partner_id = int(data.get("partner_id"))
    except (ValueError, TypeError):
        return jsonify({"error": "Enter valid order and partner IDs"}), 400

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT order_id FROM Orders WHERE order_id = %s",
            (order_id,)
        )
        if cursor.fetchone() is None:
            return jsonify({"error": "Order not found"}), 404

        cursor.execute(
            """SELECT partner_id FROM DeliveryPartner
               WHERE partner_id = %s""",
            (partner_id,)
        )
        if cursor.fetchone() is None:
            return jsonify({"error": "Delivery partner not found"}), 404

        cursor.execute(
            """UPDATE Orders
               SET delivery_partner_id = %s
               WHERE order_id = %s""",
            (partner_id, order_id)
        )
        connection.commit()

        return jsonify({
            "message": "Delivery partner assigned successfully",
            "order_id": order_id,
            "partner_id": partner_id
        })

    except Exception:
        connection.rollback()
        app.logger.exception("Failed to assign delivery partner")
        return jsonify({"error": "Could not assign delivery partner"}), 500

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    app.run(debug=True)
