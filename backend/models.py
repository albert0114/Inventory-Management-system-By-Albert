from datetime import datetime

from extensions import db


class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    barcode = db.Column(db.String(50))
    quantity = db.Column(db.Integer)
    cost = db.Column(db.Float)
    price = db.Column(db.Float)
    warehouse = db.Column(db.String(50))
    organization_id = db.Column(db.Integer)


class Sale(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer)
    quantity = db.Column(db.Integer)
    total = db.Column(db.Float)
    profit = db.Column(db.Float)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    organization_id = db.Column(db.Integer)
