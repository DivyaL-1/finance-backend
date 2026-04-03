from flask import Flask
from config import Config
from extensions import mysql, jwt   

app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
mysql.init_app(app)
jwt.init_app(app)

# Import routes AFTER initialization
from auth import auth_bp
from records import records_bp
from dashboard import dashboard_bp

app.register_blueprint(auth_bp)
app.register_blueprint(records_bp)
app.register_blueprint(dashboard_bp)

if __name__ == "__main__":
    app.run(debug=True)