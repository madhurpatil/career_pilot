from extensions import db
from flask_login import UserMixin
from werkzeug.security import check_password_hash

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100), unique=True)
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(200))

    name = db.Column(db.String(100))
    branch = db.Column(db.String(100))
    year = db.Column(db.String(50))

    profile_pic = db.Column(db.String(200), default="default.png")

    def check_password(self, password_input):
        return check_password_hash(self.password, password_input)