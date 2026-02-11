from sqlalchemy import and_, or_

from models import Cities
from pagination import encode_cursor

MAX_QUERY_TOKENS = 6


def normalize_query(raw_query):
    if raw_query is None:
        return ""
    return raw_query.strip()


def is_numeric_query(query):
    return query.isdigit()


def parse_query_tokens(query, max_tokens=MAX_QUERY_TOKENS):
    tokens = []
    for raw_token in query.split(","):
        token = raw_token.strip()
        if token:
            tokens.append(token)
        if len(tokens) >= max_tokens:
            break
    return tokens


def build_token_filter(token):
    pattern = f"%{token}%"
    filters = [
        Cities.name.ilike(pattern),
        Cities.country.ilike(pattern),
        Cities.description.ilike(pattern),
    ]

    if is_numeric_query(token):
        filters.append(Cities.population == int(token))

    return or_(*filters)


def build_cursor_filter(cursor):
    if not cursor:
        return None

    return or_(
        Cities.name > cursor["name"],
        and_(Cities.name == cursor["name"], Cities.id > cursor["id"]),
    )


def search_cities_paginated(raw_query, limit=100, cursor=None):
    query = normalize_query(raw_query)
    if not query:
        return [], None, False

    tokens = parse_query_tokens(query)
    if not tokens:
        return [], None, False

    token_filters = [build_token_filter(token) for token in tokens]
    cursor_filter = build_cursor_filter(cursor)
    if cursor_filter is not None:
        token_filters.append(cursor_filter)

    cities = (
        Cities.query.filter(and_(*token_filters))
        .order_by(Cities.name.asc(), Cities.id.asc())
        .limit(limit + 1)
        .all()
    )

    has_more = len(cities) > limit
    page = cities[:limit]
    next_cursor = None

    if has_more and page:
        next_cursor = encode_cursor(page[-1].name, page[-1].id)

    return page, next_cursor, has_more


def search_cities(raw_query, limit=100):
    results, _, _ = search_cities_paginated(raw_query, limit=limit)
    return results
