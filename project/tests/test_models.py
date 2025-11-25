from project.models import sample_user


def test_sample_user_fields():
    u = sample_user()
    assert u.id == 1
    assert u.name == "Alice"
    assert u.email == "alice@example.com"


def test_to_dict():
    u = sample_user()
    d = u.to_dict()
    assert d == {"id": 1, "name": "Alice", "email": "alice@example.com"}
