from extensions import db
from datetime import datetime

class Analysis(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    score = db.Column(db.Float)
    salary = db.Column(db.String(100))
    resume_name = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
