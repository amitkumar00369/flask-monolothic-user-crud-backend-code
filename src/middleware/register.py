from flask import request, jsonify
import time

def register_middleware(app):

    @app.before_request
    def before_request():
        request.start_time = time.time()

        if request.method in ["POST", "PUT"]:
            if not request.is_json:
                return jsonify({"error": "JSON body required"}), 400
        return None

    @app.after_request
    def after_request(response):
        duration = time.time() - request.start_time
        response.headers["X-Response-Time"] = f"{duration:.3f}s"
        return response
