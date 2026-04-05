from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
@app.route('/')
def home():
    return "Finance Backend API is running"

# ---------------- DATABASE ----------------
def get_db():
    conn = sqlite3.connect('finance.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        role TEXT,
        status TEXT
    )
    ''')

    cur.execute('''
    CREATE TABLE IF NOT EXISTS records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount REAL,
        type TEXT,
        category TEXT,
        date TEXT,
        notes TEXT
    )
    ''')

    conn.commit()
    conn.close()

init_db()

# ---------------- ROLE CHECK ----------------
def check_role(required_roles):
    role = request.headers.get("role")
    if role not in required_roles:
        return False
    return True

# ---------------- USER APIs ----------------
@app.route('/users', methods=['POST'])
def create_user():
    data = request.json

    name = data.get("name")
    role = data.get("role")
    status = data.get("status", "active")

    if not name or role not in ["viewer", "analyst", "admin"]:
        return jsonify({"error": "Invalid user data"}), 400

    conn = get_db()
    conn.execute("INSERT INTO users (name, role, status) VALUES (?, ?, ?)",
                 (name, role, status))
    conn.commit()
    conn.close()

    return jsonify({"message": "User created"})


@app.route('/users', methods=['GET'])
def get_users():
    conn = get_db()
    users = conn.execute("SELECT * FROM users").fetchall()
    conn.close()

    return jsonify([dict(u) for u in users])

# ---------------- RECORD APIs ----------------
@app.route('/records', methods=['POST'])
def add_record():
    if not check_role(["admin"]):
        return jsonify({"error": "Access denied"}), 403

    data = request.json

    amount = data.get("amount")
    type_ = data.get("type")
    category = data.get("category")
    date = data.get("date", "")
    notes = data.get("notes", "")

    if amount is None or type_ not in ["income", "expense"]:
        return jsonify({"error": "Invalid record data"}), 400

    conn = get_db()
    conn.execute('''
    INSERT INTO records (amount, type, category, date, notes)
    VALUES (?, ?, ?, ?, ?)
    ''', (amount, type_, category, date, notes))
    conn.commit()
    conn.close()

    return jsonify({"message": "Record added"})


@app.route('/records', methods=['GET'])
def get_records():
    type_filter = request.args.get("type")
    conn = get_db()

    if type_filter:
        records = conn.execute(
            "SELECT * FROM records WHERE type=?",
            (type_filter,)
        ).fetchall()
    else:
        records = conn.execute("SELECT * FROM records").fetchall()

    conn.close()
    return jsonify([dict(r) for r in records])

# ---------------- SUMMARY ----------------
@app.route('/summary', methods=['GET'])
def get_summary():
    conn = get_db()

    income = conn.execute("SELECT SUM(amount) FROM records WHERE type='income'").fetchone()[0] or 0
    expense = conn.execute("SELECT SUM(amount) FROM records WHERE type='expense'").fetchone()[0] or 0

    conn.close()

    return jsonify({
        "total_income": income,
        "total_expense": expense,
        "balance": income - expense
    })


# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)