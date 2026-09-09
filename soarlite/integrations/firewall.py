"""Firewall integration (PAN-OS style dynamic block list via our gateway API)."""
from soarlite.http import post_json


class Firewall:
    def __init__(self, cfg):
        self.url = cfg["url"].rstrip("/")
        self.token = cfg.get("token")

    def block(self, ip, reason, ttl_hours=24):
        return post_json(
            f"{self.url}/api/block",
            {"ip": ip, "reason": reason, "ttl_hours": ttl_hours},
            token=self.token,
        )
