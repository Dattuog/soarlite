from soarlite.registry import action


@action("notify")
def notify(ctx, ticket, text):
    """Add a comment to the alert's ticket."""
    ctx.ticketing.comment(ticket, text)
    return {"ticket": ticket}
