from db.db import db
from datetime import datetime
import json

class Orders(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    total = db.Column(db.Float, nullable=False)
    products_json = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __init__(self, username, email, total, products_json):
        self.username = username
        self.email = email
        self.total = total
        self.products_json = products_json
