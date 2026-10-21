from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

db=SQLAlchemy()

def create_app():
    app =Flask(__name__)
    CORS(app)
    db.init_app(app)

    @app.route('/api/test')
    def test_api():
        return jsonify({"status":"ok", "message":"Backend is working"})


    return app

