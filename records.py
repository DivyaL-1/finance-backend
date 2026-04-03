from flask import Blueprint, request
from flask_jwt_extended import get_jwt_identity
from extensions import mysql
from middleware import role_required

records_bp = Blueprint('records', __name__)

# CREATE RECORD (Admin only)
@records_bp.route('/records', methods=['POST'])
@role_required([3])
def create_record():
    data = request.json
    user_id = get_jwt_identity()

    # Validation
    if not data.get('amount'):
        return {"error": "Amount required"}, 400

    if data.get('type') not in ['income', 'expense']:
        return {"error": "Invalid type"}, 400

    cur = mysql.connection.cursor()
    cur.execute("""
        INSERT INTO records (user_id, amount, type, category, date, notes)
        VALUES (%s,%s,%s,%s,%s,%s)
    """, (
        user_id,
        data['amount'],
        data['type'],
        data['category'],
        data['date'],
        data['notes']
    ))

    mysql.connection.commit()
    return {"message": "Record created"}, 201


# GET RECORDS (Viewer, Analyst, Admin)
@records_bp.route('/records', methods=['GET'])
@role_required([1, 2, 3])
def get_records():
    type_filter = request.args.get('type')
    category_filter = request.args.get('category')
    date_filter = request.args.get('date')

    query = "SELECT * FROM records WHERE 1=1"
    params = []

    if type_filter:
        query += " AND type=%s"
        params.append(type_filter)

    if category_filter:
        query += " AND category=%s"
        params.append(category_filter)

    if date_filter:
        query += " AND date=%s"
        params.append(date_filter)

    cur = mysql.connection.cursor()
    cur.execute(query, tuple(params))
    rows = cur.fetchall()

    records = []
    for r in rows:
        records.append({
            "id": r[0],
            "user_id": r[1],
            "amount": r[2],
            "type": r[3],
            "category": r[4],
            "date": str(r[5]),
            "notes": r[6]
        })

    return {"records": records}


# UPDATE RECORD (Admin only)
@records_bp.route('/records/<int:id>', methods=['PUT'])
@role_required([3])
def update_record(id):
    data = request.json

    cur = mysql.connection.cursor()
    cur.execute("""
        UPDATE records
        SET amount=%s, type=%s, category=%s, date=%s, notes=%s
        WHERE id=%s
    """, (
        data['amount'],
        data['type'],
        data['category'],
        data['date'],
        data['notes'],
        id
    ))

    mysql.connection.commit()
    return {"message": "Record updated"}


# DELETE RECORD (Admin only)
@records_bp.route('/records/<int:id>', methods=['DELETE'])
@role_required([3])
def delete_record(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM records WHERE id=%s", (id,))
    mysql.connection.commit()

    return {"message": "Deleted"}