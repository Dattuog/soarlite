from soarlite import registry
from soarlite.playbook import load_playbooks, match
from soarlite.runner import process_alert


def test_every_playbook_step_names_a_known_action():
    known = set(registry.names())
    for book in load_playbooks():
        for step in book["steps"]:
            assert step["action"] in known, (book["name"], step["action"])


def test_phishing_alert_matches_phishing_triage():
    assert match({"rule": "phish.reported"})["name"] == "phishing-triage"


def test_dry_run_performs_no_actions(ctx, monkeypatch):
    called = []
    monkeypatch.setattr("soarlite.actions.quarantine.post_json", lambda *a, **k: called.append(a))
    ctx.dry_run = True
    process_alert({"rule": "phish.reported", "host": "mail01", "src_ip": "203.0.113.9",
                   "message_id": "<abc@x>", "user": "a.rao"}, ctx)
    assert called == []
    assert any(line.startswith("[dry-run] quarantine_email") for line in ctx.log)


def test_bruteforce_alert_matches_brute_force():
    assert match({"rule": "auth.bruteforce"})["name"] == "brute-force"
