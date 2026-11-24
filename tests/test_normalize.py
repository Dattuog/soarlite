from soarlite.normalize import normalize_host


def test_lowercases_and_strips_corp_domain():
    assert normalize_host("WEB01.corp.example") == "web01"


def test_strips_trailing_dot():
    assert normalize_host("db02.local.") == "db02"


def test_leaves_short_names_alone():
    assert normalize_host("mail01") == "mail01"
