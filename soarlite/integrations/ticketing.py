"""Ticketing integration."""
from soarlite.http import post_json


class Ticketing:
    def __init__(self, cfg):
        self.url = cfg["url"].rstrip("/")
        self.token = cfg.get("token")

    def create(self, title, body, severity="medium"):
        resp = post_json(
            f"{self.url}/api/tickets",
            {"title": title, "body": body, "severity": severity},
            token=self.token,
        )
        return resp["id"]

    def comment(self, ticket_id, text):
        post_json(f"{self.url}/api/tickets/{ticket_id}/comments", {"text": text}, token=self.token)
