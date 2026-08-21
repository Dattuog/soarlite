"""Load playbooks and run them for an alert."""
from importlib import resources

import yaml

from soarlite import registry


def load_playbooks():
    books = []
    for entry in sorted(resources.files("soarlite.playbooks").iterdir(), key=lambda p: p.name):
        if entry.name.endswith(".yaml"):
            books.append(yaml.safe_load(entry.read_text()))
    return books


def match(alert, books=None):
    rule = alert.get("rule", "")
    for book in books or load_playbooks():
        if rule.startswith(book["match"]):
            return book
    return None


def _render(value, alert, ticket):
    if not isinstance(value, str):
        return value
    out = value.replace("{ticket}", str(ticket))
    for k, v in alert.items():
        out = out.replace("{alert.%s}" % k, str(v))
    return out


def run_playbook(book, alert, ticket, ctx):
    ctx.say(f"playbook {book['name']} for ticket {ticket}")
    results = []
    for step in book["steps"]:
        params = {k: _render(v, alert, ticket) for k, v in step.get("params", {}).items()}
        results.append(registry.get(step["action"])(ctx, **params))
    return results
