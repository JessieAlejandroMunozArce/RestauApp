from models import db

class Table(db.Model):
    __tablename__ = 'tables'

    id = db.Column(db.Integer, primary_key=True)
    number = db.Column(db.Integer, nullable=False, unique=True)
    status = db.Column(db.String(20), default="Libre")  # Libre / Ocupada / Pagada
