from flask import Flask

from models import db
from routes import api


DEFAULT_DATABASE_URI = "sqlite:///my_database.db"


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SQLALCHEMY_DATABASE_URI=DEFAULT_DATABASE_URI,
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )

    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    app.register_blueprint(api)

    with app.app_context():
        db.create_all()

    @app.route("/")
    def index():
        return "Flask with SQLite is set up!"

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
