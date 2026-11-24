# Changelog

## 0.4.0 — 2026-11-24
- Normalize hostnames (lowercase, strip `.corp.example` / `.corp` / `.local`) so
  tickets and playbooks always name a machine the same way.
- Include the alert's event time (`ts`) in the de-dup key, so an alert that fires
  again after its ticket was closed opens a new ticket.

## 0.3.0 — 2026-09-09
- `block_ip` ported from the v1 response scripts; new `brute-force` playbook.

## 0.2.0 — 2026-08-21
- Playbooks and the action registry, with `--dry-run`.
- `phishing-triage` playbook.

## 0.1.0 — 2026-08-04
- First version: `replay`, `ingest`, de-dup store, ticketing.
