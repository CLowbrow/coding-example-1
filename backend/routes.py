from flask import Blueprint, request

from models import Cities
from search_service import search_cities


api = Blueprint("api", __name__)


@api.route("/cities_count")
def cities_count():
    cities = Cities.query.all()
    return {"count": len(cities)}


@api.route("/api/cities/search")
def city_search():
    query = request.args.get("q", "")
    cities = search_cities(query)
    return {"results": [city.to_dict() for city in cities]}
