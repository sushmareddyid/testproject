from dataclasses import dataclass, asdict


@dataclass
class User:
    id: int
    name: str
    email: str

    def to_dict(self) -> dict:
        return asdict(self)


def sample_user() -> User:
    """Return a sample User instance for demonstration."""
    return User(id=1, name="Alice", email="alice@example.com")
