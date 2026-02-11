from sqlalchemy import and_, or_

from models import Cities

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


def search_cities(raw_query, limit=100):
    query = normalize_query(raw_query)
    if not query:
        return []

    tokens = parse_query_tokens(query)
    if not tokens:
        return []

    token_filters = [build_token_filter(token) for token in tokens]

    return (
        Cities.query.filter(and_(*token_filters))
        .order_by(Cities.name.asc())
        .limit(limit)
        .all()
    )
