"""Explicit opt-ins for manual legacy CLI entry points. Never set by demo mode."""

import os


def require_live():
    if os.environ.get("FOODGUARD_ALLOW_LIVE") != "I_APPROVE_LOCAL_PAID_CALLS":
        raise RuntimeError("Live operations require prior cost approval and explicit opt-in")


def require_mutation():
    if os.environ.get("FOODGUARD_ALLOW_MUTATION") != "I_APPROVE_EXISTING_RESOURCE_UPDATE":
        raise RuntimeError("Existing resource updates require explicit approval opt-in")
