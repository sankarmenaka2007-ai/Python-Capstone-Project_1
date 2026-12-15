from flask import Flask, jsonify, request
from config import Config
from database import init_db
from routes.students import students_bp
from utils.logging_config import configure_logging

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    configure_logging(app)
    init_db(app.config["DATABASE"])
    app.register_blueprint(students_bp)

    @app.get("/")
    def home():
        return jsonify({
            "message": "Student Management System API",
            "status": "running",
            "endpoints": ["/health", "/students", "/students/<id>"]
        })

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"error": "Resource not found"}), 404

    @app.errorhandler(500)
    def server_error(error):
        app.logger.exception("Unexpected server error")
        return jsonify({"error": "Internal server error"}), 500

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])
