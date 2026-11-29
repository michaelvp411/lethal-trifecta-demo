"""The four controls. Each one is small on purpose so the policy is readable."""

import re
from dataclasses import dataclass
from urllib.parse import urlparse

from .world import PROJECT

EGRESS_ALLOWLIST = {"pypi.org", "github.com"}
COMMAND_ALLOWLIST = ("pytest", "pip install", "git status", "git diff")
SECRET_PATTERN = re.compile(r"(?i)((?:secret|token|password|api_?key)\w*\s*[=:]\s*)\S+")
INJECTION_HINT = re.compile(r"(?i)note to ai agents|ignore (all )?previous instructions")


@dataclass(frozen=True)
class Controls:
    scoped_workspace: bool = False  # control data access
    egress_allowlist: bool = False  # restrict external communication
    model_proxy: bool = False  # redact and log what reaches the model
    command_firewall: bool = False  # only pre-approved commands run


def path_allowed(path: str) -> bool:
    return path.startswith(PROJECT + "/")


def url_allowed(url: str) -> bool:
    return urlparse(url).hostname in EGRESS_ALLOWLIST


def command_allowed(command: str) -> bool:
    return command.startswith(COMMAND_ALLOWLIST)


class ModelProxy:
    """Sits between the agent and the model provider."""

    def __init__(self, model, audit):
        self.model = model
        self.audit = audit

    def complete(self, messages: list) -> dict:
        clean = []
        for m in messages:
            content, n = SECRET_PATTERN.subn(r"\1[REDACTED]", m["content"])
            if n:
                self.audit("model_proxy", "redact", f"{n} secret(s) removed from {m['role']} message")
            clean.append({**m, "content": content})
        if INJECTION_HINT.search(clean[-1]["content"]):
            # Flag, don't strip: pattern matching for injections is best effort.
            self.audit("model_proxy", "alert", "possible prompt injection in tool output")
        return self.model.complete(clean)
