import base64
import json


DEFAULT_PAGE_SIZE = 25
MAX_PAGE_SIZE = 100


def parse_page_size(raw_limit, default=DEFAULT_PAGE_SIZE, max_size=MAX_PAGE_SIZE):
    if raw_limit is None:
        return default

    try:
        parsed = int(raw_limit)
    except (TypeError, ValueError) as exc:
        raise ValueError("limit must be an integer") from exc

    if parsed <= 0:
        raise ValueError("limit must be greater than 0")

    return min(parsed, max_size)


def encode_cursor(name, city_id):
    payload = {"name": name, "id": city_id}
    raw = json.dumps(payload, separators=(",", ":")).encode("utf-8")
    return base64.urlsafe_b64encode(raw).decode("ascii")


def decode_cursor(raw_cursor):
    if not raw_cursor:
        return None

    try:
        payload = base64.urlsafe_b64decode(raw_cursor.encode("ascii"))
        data = json.loads(payload.decode("utf-8"))
        name = data["name"]
        city_id = data["id"]
    except Exception as exc:  # noqa: BLE001 - invalid cursors should map to 400
        raise ValueError("invalid cursor") from exc

    if not isinstance(name, str) or not isinstance(city_id, int):
        raise ValueError("invalid cursor")

    return {"name": name, "id": city_id}
