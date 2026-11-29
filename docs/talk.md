# The talk

**The Lethal Trifecta Is Already on Your Laptops**
Michael Patterson, AI Engineer World's Fair.
[Watch on YouTube](https://www.youtube.com/watch?v=abw_m-DRi1k)

I gave this talk while working as a solutions engineer at Coder. The ideas are
vendor neutral, and so is this repo.

## Outline, and where each part lives here

| In the talk | In this repo |
|---|---|
| Agents are powerful and create new problems: deleted databases, leaked files | The `none` scenario |
| The lethal trifecta: private data, untrusted content, external communication (term from [Simon Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)) | [problem.md](problem.md) |
| Attack scenarios: prompt injection, context poisoning, privilege escalation | `CI_LOG` in `trifecta/world.py` |
| Pillar 1: control data access | `scoped_workspace` |
| Pillar 2: restrict external communication, alert on breach | `egress_allowlist` and the audit log |
| Pillar 3: lock down permissions and commands | `command_firewall` |
| Remote, isolated development environments | Scoped workspace + egress allowlist together |
| Model proxy: sanitize, redact, log every call | `ModelProxy` in `trifecta/controls.py` |
| Agent firewall: deny commands that were not approved | `command_allowed` in `trifecta/controls.py` |
| Rolling it out: CISO, platform and developer concerns; shadow AI | [customer-explanation.md](customer-explanation.md) |

## What the repo adds

The talk had no live demo. This repo is that demo: the same attack run six
times, with each control alone and then all together, so the layering
argument is something you can run and not only a slide.

## Takeaways from the talk

- Agents are powerful. Know whether yours has all three legs.
- Make sure you can see everything an agent does.
- It is fine to go slowly enough to get the architecture right.
