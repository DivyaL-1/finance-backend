from flask_jwt_extended import get_jwt_identity, verify_jwt_in_request
from functools import wraps
from extensions import mysql

def role_required(allowed_roles):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            user_id = get_jwt_identity()

            cur = mysql.connection.cursor()
            cur.execute("SELECT role_id FROM users WHERE id=%s", (user_id,))
            result = cur.fetchone()

            # user not found safety
            if not result:
                return {"error": "User not found"}, 404

            role = result[0]

            if role not in allowed_roles:
                return {"error": "Access denied"}, 403

            return fn(*args, **kwargs)

        return wrapper
    return decorator