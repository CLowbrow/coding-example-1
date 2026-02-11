from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


class Cities(db.Model):
    __tablename__ = "cities"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    country = db.Column(db.String(120), nullable=False)
    description = db.Column(db.String(), nullable=False)
    population = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "country": self.country,
            "description": self.description,
            "population": self.population,
        }
