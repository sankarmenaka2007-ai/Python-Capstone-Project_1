from functools import wraps
from flask import request, jsonify, current_app

def require_api_key(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        provided_key = request.headers.get("X-API-Key")
        if not provided_key or provided_key != current_app.config["API_KEY"]:
            return jsonify({"error": "Unauthorized. Provide a valid X-API-Key."}), 401
        return func(*args, **kwargs)
    return wrapper
