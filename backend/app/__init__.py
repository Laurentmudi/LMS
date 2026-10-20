from flask import Flask, jsonify
from flask_cors import CORS

def create_app():
    app =Flask(__name__)
    CORS(app)

    @app.route('/api/test')
    def test_api():
        return jsonify({"status":"ok", "message":"Backend is working"})


    return app

