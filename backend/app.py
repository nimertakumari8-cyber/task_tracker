from flask import Flask
from config import Config
from extensions import db, bcrypt, login_manager
from flask_cors import CORS


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app, supports_credentials=True)

    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)

    # register blueprints
    from routes.auth import auth_bp
    from routes.tasks import task_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(task_bp, url_prefix="/tasks")

    # ✅ add home route (IMPORTANT)
    @app.route("/")
    def home():
        return "Task Tracker API is running!"

    with app.app_context():
        db.create_all()

    return app


# create app instance
app = create_app()

if __name__ == "__main__":
    app.run(debug=True)