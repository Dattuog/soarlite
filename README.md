# soarlite

A small SOAR runner for our SOC. It reads SIEM alerts (JSON lines), de-duplicates
them, opens one ticket per alert and runs the matching response playbook.

## Install

    pip install -e '.[test]'

## Use

    soarlite replay alerts.jsonl            # process a file of alerts
    soarlite replay alerts.jsonl --dry-run  # print what would happen, change nothing
    soarlite ingest < alert.json            # process one alert (used by the SIEM webhook)

## Configuration

Integrations are read from `$XDG_CONFIG_HOME/soarlite/integrations.yaml`
(default `~/.config/soarlite/integrations.yaml`):

```yaml
ticketing:
  url: https://tickets.example.internal
  token: ...
mail:
  url: https://mailgw.example.internal
  token: ...
firewall:
  url: https://fw-gw.example.internal
  token: ...
```

## Playbooks

Playbooks live in `soarlite/playbooks/*.yaml`. Each one matches alerts by rule
prefix and lists steps; every step names an action from `soarlite/actions/`.
Actions are registered with `@action`, which makes them respect `--dry-run`.
Actions ported from the v1 scripts use `@legacy_action`, which adapts the old
`fn(ctx, params)` signature.

De-duplication state lives in `$XDG_DATA_HOME/soarlite/state.db`
(default `~/.local/share/soarlite/state.db`).

## Tests

    pytest
