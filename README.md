# 🍔 QuickBite – Food Delivery Management System

QuickBite is a web-based Food Delivery Management System developed using **Python, Flask, MySQL, HTML, CSS, and JavaScript**. It provides a user-friendly interface for browsing food items and placing orders, supported by a MySQL database.

## ✨ Features

- **Dynamic Food Menu:** Fetches food items and prices from the MySQL database.
- **Order Placement:** Accepts customer details, food selection, and quantity.
- **Automatic Bill Calculation:** Calculates the total order amount based on item price and quantity.
- **Order Tracking:** Retrieves order details and delivery status using an order ID.
- **Delivery Partner Assignment:** Supports assigning a delivery partner to an order.
- **Database Connectivity:** Uses MySQL to store and retrieve application data.

## 🛠️ Technologies Used

- Python
- Flask
- MySQL
- HTML
- CSS
- JavaScript
- mysql-connector-python
- python-dotenv

## 📁 Project Structure

```text
QuickBite-Food-Delivery-System/
├── app.py
├── requirements.txt
├── .gitignore
├── static/
│   ├── burger.jpg
│   ├── style.css
│   └── script.js
└── templates/
    └── index.html
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Akay49/QuickBite-Food-Delivery-System.git
cd QuickBite-Food-Delivery-System
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Create the `food_delivery` database and configure the required tables:

- Customers
- Menu
- Orders
- DeliveryPartner

### 5. Configure environment variables

Create a `.env` file in the project root directory:

```env
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=food_delivery
```

Replace the placeholder values with your MySQL credentials.

### 6. Run the application

```bash
python3 app.py
```

Open `http://127.0.0.1:5001/` in your browser (or use the port shown by Flask).

## 🗄️ Database

QuickBite uses MySQL to manage customer information, food menu items, orders, delivery partners, and related delivery data.

## 🔐 Security

- Database credentials are stored in environment variables.
- `.env` is excluded from Git using `.gitignore`.
- Virtual environment files are excluded from version control.

## 🎯 Project Objective

The project demonstrates the practical implementation of DBMS concepts through a web-based application, integrating frontend development, backend programming, and relational database management.

---

**Developed as a DBMS Mini Project.**
