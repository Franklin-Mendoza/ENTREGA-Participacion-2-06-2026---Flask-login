from flask_login import UserMixin
from app.app import db

class Usuario(UserMixin, db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    rol = db.Column(db.String(20), default="usuario")

    def get_id(self):
        return str(self.id)

    def __repr__(self):
        return f"<Usuario: {self.username}>"
