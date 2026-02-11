import pytest

from app import create_app
from models import Cities, db


@pytest.fixture
def client():
    app = create_app(
        {
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite://",
        }
    )

    with app.app_context():
        db.create_all()
        db.session.add_all(
            [
                Cities(
                    name="Tokyo",
                    country="Japan",
                    description="Capital city of Japan",
                    population=13929286,
                ),
                Cities(
                    name="Santiago",
                    country="Chile",
                    description="Large city in Chile",
                    population=6148080,
                ),
                Cities(
                    name="San Diego",
                    country="United States",
                    description="California coastal city",
                    population=1386932,
                ),
            ]
        )
        db.session.commit()

    with app.test_client() as test_client:
        yield test_client


def test_city_search_matches_name(client):
    response = client.get("/api/cities/search?q=San")
    body = response.get_json()

    assert response.status_code == 200
    assert len(body["results"]) == 2


def test_city_search_matches_country(client):
    response = client.get("/api/cities/search?q=Japan")
    body = response.get_json()

    assert response.status_code == 200
    assert body["results"][0]["name"] == "Tokyo"


def test_city_search_matches_description(client):
    response = client.get("/api/cities/search?q=coastal")
    body = response.get_json()

    assert response.status_code == 200
    assert body["results"][0]["name"] == "San Diego"


def test_city_search_matches_population(client):
    response = client.get("/api/cities/search?q=6148080")
    body = response.get_json()

    assert response.status_code == 200
    assert body["results"][0]["name"] == "Santiago"


def test_city_search_handles_empty_query(client):
    response = client.get("/api/cities/search?q=   ")
    body = response.get_json()

    assert response.status_code == 200
    assert body["results"] == []


def test_city_search_supports_multi_field_query(client):
    response = client.get("/api/cities/search?q=Japan,capital")
    body = response.get_json()

    assert response.status_code == 200
    assert len(body["results"]) == 1
    assert body["results"][0]["name"] == "Tokyo"


def test_city_search_multi_field_requires_all_tokens(client):
    response = client.get("/api/cities/search?q=Japan,coastal")
    body = response.get_json()

    assert response.status_code == 200
    assert body["results"] == []


def test_city_search_supports_multi_field_with_numeric_token(client):
    response = client.get("/api/cities/search?q=Chile,6148080")
    body = response.get_json()

    assert response.status_code == 200
    assert len(body["results"]) == 1
    assert body["results"][0]["name"] == "Santiago"
