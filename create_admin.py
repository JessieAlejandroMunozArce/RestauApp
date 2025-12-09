from app import app, db
from models.user import User

with app.app_context():
    admin = User(username="admin", role="admin")
    admin.set_password("1234")  # puedes cambiar la contraseña
    db.session.add(admin)
    db.session.commit()

    print("Usuario admin creado correctamente.")
