from soarlite.runner import process_alert

ALERT = {"rule": "auth.impossible_travel", "host": "web01", "src_ip": "198.51.100.4", "severity": "high"}


def test_same_alert_twice_opens_one_ticket(ctx):
    process_alert(dict(ALERT), ctx)
    process_alert(dict(ALERT), ctx)
    assert len(ctx.ticketing.created) == 1


def test_different_hosts_open_separate_tickets(ctx):
    process_alert(dict(ALERT), ctx)
    process_alert(dict(ALERT, host="web02"), ctx)
    assert len(ctx.ticketing.created) == 2
