"""block_ip, ported from the v1 response scripts (scripts/v1/block.py)."""
from soarlite.integrations.firewall import Firewall
from soarlite.registry import legacy_action


@legacy_action("block_ip")
def block_ip(ctx, params):
    ip = params["ip"]
    ttl = int(params.get("ttl_hours", 24))
    fw = Firewall(ctx.config["firewall"])
    resp = fw.block(ip, params.get("reason", "soarlite"), ttl_hours=ttl)
    return resp
