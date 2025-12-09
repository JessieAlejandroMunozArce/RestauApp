from models import db

class OrderItem(db.Model):
    __tablename__ = 'order_items'

    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'))
    dish_id = db.Column(db.Integer, db.ForeignKey('dishes.id'))
    quantity = db.Column(db.Integer, default=1)

    dish = db.relationship("Dish")
