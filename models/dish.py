from models import db

class Dish(db.Model):
    __tablename__ = 'dishes'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)

    # Nuevo campo para que no marque error
    description = db.Column(db.Text, default="")

    price = db.Column(db.Float, nullable=False)

    # Category puede ser opcional, por eso default
    category = db.Column(db.String(80), default="General")

    available = db.Column(db.Boolean, default=True)

    # archivo de imagen
    image = db.Column(db.String(255))
