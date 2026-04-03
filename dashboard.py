from flask import Blueprint
from flask_jwt_extended import verify_jwt_in_request
from extensions import mysql
from middleware import role_required

dashboard_bp = Blueprint('dashboard', __name__)


# TOTAL SUMMARY
@dashboard_bp.route('/dashboard', methods=['GET'])
@role_required([2,3])   # Analyst, Admin
def summary():
    verify_jwt_in_request()

    cur = mysql.connection.cursor()

    cur.execute("SELECT SUM(amount) FROM records WHERE type='income'")
    income = cur.fetchone()[0] or 0

    cur.execute("SELECT SUM(amount) FROM records WHERE type='expense'")
    expense = cur.fetchone()[0] or 0

    return {
        "total_income": income,
        "total_expense": expense,
        "net_balance": income - expense
    }


# CATEGORY WISE SUMMARY
@dashboard_bp.route('/dashboard/category', methods=['GET'])
@role_required([2,3])
def category_summary():
    verify_jwt_in_request()

    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT category, SUM(amount)
        FROM records
        GROUP BY category
    """)

    rows = cur.fetchall()

    data = []
    for r in rows:
        data.append({
            "category": r[0],
            "total": r[1]
        })

    return {"category_summary": data}


# RECENT ACTIVITY
@dashboard_bp.route('/dashboard/recent', methods=['GET'])
@role_required([2,3])
def recent():
    verify_jwt_in_request()

    cur = mysql.connection.cursor()
    cur.execute("""
        SELECT amount, type, category, date
        FROM records
        ORDER BY date DESC
        LIMIT 5
    """)

    rows = cur.fetchall()

    data = []
    for r in rows:
        data.append({
            "amount": r[0],
            "type": r[1],
            "category": r[2],
            "date": str(r[3])
        })

    return {"recent": data}