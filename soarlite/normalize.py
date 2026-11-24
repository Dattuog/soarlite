"""Normalize alert fields so the same machine is always named the same way."""

DOMAIN_SUFFIXES = (".corp.example", ".corp", ".local")


def normalize_host(host):
    host = (host or "").strip().rstrip(".").lower()
    for suffix in DOMAIN_SUFFIXES:
        if host.endswith(suffix):
            host = host[: -len(suffix)]
            break
    return host


def normalize_alert(alert):
    out = dict(alert)
    out["host"] = normalize_host(alert.get("host"))
    return out
