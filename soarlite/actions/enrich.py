import ipaddress

from soarlite.registry import action


@action("enrich_ip")
def enrich_ip(ctx, ip):
    """Classify an IP so later steps can skip internal addresses."""
    addr = ipaddress.ip_address(ip)
    info = {"ip": ip, "internal": addr.is_private}
    ctx.say(f"enrich_ip {ip}: {'internal' if info['internal'] else 'external'}")
    return info
