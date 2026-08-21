from soarlite.http import post_json
from soarlite.registry import action


@action("quarantine_email")
def quarantine_email(ctx, message_id):
    """Move a reported email to quarantine in the mail gateway."""
    cfg = ctx.config["mail"]
    return post_json(f"{cfg['url'].rstrip('/')}/api/quarantine", {"message_id": message_id}, token=cfg.get("token"))
