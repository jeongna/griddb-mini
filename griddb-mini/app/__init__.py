from flask import Flask
from .routes import bp

def create_app():
    app = Flask(__name__)
    # Blueprint 등록
    app.register_blueprint(bp)
    return app
