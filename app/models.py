from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class UserSession(db.Model):
    __tablename__ = "user_sessions"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), nullable=False)
    mac = db.Column(db.String(50), nullable=True)
    authorized_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<UserSession {self.email}>"
