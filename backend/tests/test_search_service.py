from search_service import is_numeric_query, normalize_query, parse_query_tokens


def test_normalize_query_trims_whitespace():
    assert normalize_query("  tokyo  ") == "tokyo"


def test_normalize_query_handles_none():
    assert normalize_query(None) == ""


def test_is_numeric_query_detects_digits_only():
    assert is_numeric_query("12345")
    assert not is_numeric_query("12a45")


def test_parse_query_tokens_splits_and_trims():
    assert parse_query_tokens("  japan, 100000 , coastal  ") == [
        "japan",
        "100000",
        "coastal",
    ]


def test_parse_query_tokens_ignores_empty_segments():
    assert parse_query_tokens("tokyo, , ,japan") == ["tokyo", "japan"]
