from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from .models import db
from .routes import routes
import os

def create_app():
    app = Flask(__name__)

    # Database Config
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
        "SQLALCHEMY_DATABASE_URI",
        "mysql://root:root@db/portal"
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    # Register Routes
    app.register_blueprint(routes)

    with app.app_context():
        db.create_all()

    return app

app = create_app()
