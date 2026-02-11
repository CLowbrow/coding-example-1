from flask import Blueprint, request

from models import Cities
from pagination import decode_cursor, parse_page_size
from search_service import search_cities_paginated


api = Blueprint("api", __name__)


@api.route("/cities_count")
def cities_count():
    cities = Cities.query.all()
    return {"count": len(cities)}


@api.route("/api/cities/search")
def city_search():
    query = request.args.get("q", "")
    raw_limit = request.args.get("limit")
    raw_cursor = request.args.get("cursor")

    try:
        page_size = parse_page_size(raw_limit)
        cursor = decode_cursor(raw_cursor)
    except ValueError as exc:
        return {"error": str(exc)}, 400

    cities, next_cursor, has_more = search_cities_paginated(
        query, limit=page_size, cursor=cursor
    )

    return {
        "results": [city.to_dict() for city in cities],
        "pagination": {
            "limit": page_size,
            "next_cursor": next_cursor,
            "has_more": has_more,
        },
    }
