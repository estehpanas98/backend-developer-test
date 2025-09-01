from flask import Flask
from .routes import main_bp
from .database import db_session, init_db
import datetime


def create_app():
    app = Flask(__name__)

    app.register_blueprint(main_bp, url_prefix='/api')

    @app.route('/')
    def index():
        return {
            "message": "Performance Management API",
            "status": "running",
            "available_endpoints": [
                "GET / - API information",
                "POST /api/auth/login - Login",
                "POST /api/auth/logout - Logout",
                "POST /api/reviews - Create review",
                "PUT /api/reviews/<id>/submit - Submit review",
                "GET /api/reviews/<id> - Get review details",
                "GET /api/employees/<id>/reviews - Get employee review history",
                "GET /api/employees/<id>/performance-trend - Get performance trend",
                "GET /api/employees/<id>/goals - Get employee goals",
                "GET /api/departments/<name>/summary - Get department summary"
            ]
        }

    @app.route('/health')
    def health_check():
        return {"status": "healthy", "timestamp": str(datetime.datetime.now())}

    @app.teardown_appcontext
    def shutdown_session(exception=None):
        db_session.remove()

    @app.cli.command("init-db")
    def init_db_command():
        init_db()

    return app
