import pytest

from soarlite.dedup import Store
from soarlite.runner import Context


class FakeTicketing:
    def __init__(self):
        self.created = []
        self.comments = []

    def create(self, title, body, severity="medium"):
        self.created.append(title)
        return f"T-{len(self.created)}"

    def comment(self, ticket_id, text):
        self.comments.append((ticket_id, text))


@pytest.fixture
def ctx():
    return Context(config={}, store=Store(), ticketing=FakeTicketing())
