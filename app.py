from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from config import Config
from models import db


login_manager = LoginManager()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    migrate = Migrate(app, db)
    login_manager.login_view = 'auth.login'


    from models.user import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))


    # Registrar Blueprints
    from routes.auth_routes import auth_bp
    from routes.dish_routes import dish_bp
    from routes.table_routes import table_bp
    from routes.order_routes import order_bp
    from routes.dashboard_routes import dashboard_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dish_bp)
    app.register_blueprint(table_bp)
    app.register_blueprint(order_bp)
    app.register_blueprint(dashboard_bp)


    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
