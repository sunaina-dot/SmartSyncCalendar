from models import db

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    start = db.Column(db.DateTime)
    end = db.Column(db.DateTime)
    color = db.Column(db.String(20))
    category = db.Column(db.String(50))
    user_id = db.Column(db.Integer)
