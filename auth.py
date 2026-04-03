from flask import Blueprint, request
from flask_jwt_extended import create_access_token
from extensions import mysql

auth_bp = Blueprint('auth', __name__)


# REGISTER USER
@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.json

    # Validation
    if not data.get('name') or not data.get('email') or not data.get('password'):
        return {"error": "Missing fields"}, 400

    cur = mysql.connection.cursor()

    cur.execute("""
        INSERT INTO users (name, email, password, role_id, status)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        data['name'],
        data['email'],
        data['password'],
        data['role_id'],
        'active'
    ))

    mysql.connection.commit()

    return {"message": "User registered"}, 201


# LOGIN USER
@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json

    if not data.get('email') or not data.get('password'):
        return {"error": "Email and password required"}, 400

    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT id, role_id, status
        FROM users
        WHERE email=%s AND password=%s
    """, (data['email'], data['password']))

    user = cur.fetchone()

    if not user:
        return {"error": "Invalid credentials"}, 401

    # Check inactive user
    if user[2] != 'active':
        return {"error": "User inactive"}, 403

    token = create_access_token(identity=str(user[0]))

    return {
        "token": token,
        "role_id": user[1]
    }