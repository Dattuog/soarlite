"""Action registry.

Every playbook step names an action. Actions are registered with ``@action``,
which also handles ``--dry-run``: in a dry run the action is logged, not performed.
"""

_ACTIONS = {}


def _fmt(params):
    return " ".join(f"{k}={v}" for k, v in sorted(params.items()))


def action(name):
    """Register ``fn(ctx, **params)`` as a playbook action."""

    def deco(fn):
        def run(ctx, **params):
            if ctx.dry_run:
                ctx.say(f"[dry-run] {name} {_fmt(params)}")
                return {"dry_run": True}
            return fn(ctx, **params)

        run.__name__ = fn.__name__
        run.__doc__ = fn.__doc__
        _ACTIONS[name] = run
        return fn

    return deco


def get(name):
    _load_builtin_actions()
    try:
        return _ACTIONS[name]
    except KeyError:
        raise KeyError(f"unknown action: {name}") from None


def names():
    _load_builtin_actions()
    return sorted(_ACTIONS)


def _load_builtin_actions():
    import soarlite.actions  # noqa: F401  (registers on import)


def legacy_action(name):
    """Register an action ported from the v1 scripts.

    v1 actions take ``fn(ctx, params)`` with a single params dict instead of
    keyword arguments; this adapter lets them run unchanged inside playbooks.
    """

    def deco(fn):
        def run(ctx, **params):
            if ctx.dry_run:
                ctx.say(f"[dry-run] {name} {_fmt(params)}")
            return fn(ctx, dict(params))

        run.__name__ = fn.__name__
        run.__doc__ = fn.__doc__
        _ACTIONS[name] = run
        return fn

    return deco
