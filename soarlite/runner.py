"""Process alerts: de-duplicate, open a ticket, run the matching playbook."""
from dataclasses import dataclass, field


@dataclass
class Context:
    config: dict
    store: object
    ticketing: object = None
    dry_run: bool = False
    log: list = field(default_factory=list)

    def say(self, line):
        self.log.append(line)
        print(line)


def _title(alert):
    return f"[{alert.get('rule')}] {alert.get('host')} from {alert.get('src_ip')}"


def process_alert(alert, ctx):
    from soarlite.dedup import dedup_key
    from soarlite.normalize import normalize_alert

    existing = ctx.store.seen(dedup_key(alert))
    if existing:
        ctx.say(f"duplicate of ticket {existing}: {_title(alert)}")
        return existing

    alert = normalize_alert(alert)
    key = dedup_key(alert)

    if ctx.dry_run:
        ctx.say(f"[dry-run] create_ticket {_title(alert)}")
        ticket_id = f"DRY-{key[:8]}"
    else:
        ticket_id = ctx.ticketing.create(_title(alert), alert.get("message", ""), alert.get("severity", "medium"))
        ctx.say(f"opened ticket {ticket_id}: {_title(alert)}")
    ctx.store.mark(key, ticket_id)

    from soarlite.playbook import match, run_playbook

    book = match(alert)
    if book:
        run_playbook(book, alert, ticket_id, ctx)
    return ticket_id
