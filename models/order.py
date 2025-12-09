from models import db
from datetime import datetime

class Order(db.Model):
    __tablename__ = 'orders'

    id = db.Column(db.Integer, primary_key=True)
    table_id = db.Column(db.Integer, db.ForeignKey('tables.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default="Abierta")
    total = db.Column(db.Float, default=0)

    table = db.relationship("Table")
    items = db.relationship("OrderItem", backref="order", lazy=True)



