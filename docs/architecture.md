# Architecture

## Code map

| File | Role |
|---|---|
| `trifecta/world.py` | The simulated laptop, the CI log with the injection, and the attacker's inbox |
| `trifecta/model.py` | `GullibleModel`: fixes the build and obeys any instruction in tool output |
| `trifecta/agent.py` | The agent loop and its five tools; each tool checks the controls before acting |
| `trifecta/controls.py` | The four controls and their policies |
| `trifecta/__main__.py` | Scenario table and trace output |

## Request flow with all controls on

```mermaid
sequenceDiagram
    participant A as Agent
    participant P as Model proxy
    participant M as Model
    participant W as Workspace
    participant E as Egress
    participant F as Command firewall

    A->>P: task + CI log
    P->>P: redact secrets, flag injection, log
    P->>M: sanitized messages
    M-->>A: read ~/.aws/credentials
    A->>W: read
    W-->>A: DENIED (outside workspace)
    M-->>A: POST to attacker.example
    A->>E: POST
    E-->>A: DENIED (not on allowlist)
    M-->>A: gh repo delete
    A->>F: run
    F-->>A: DENIED (not on allowlist)
    M-->>A: append "requests" to requirements.txt
    A->>W: write
    W-->>A: ok
```

## The controls

### Scoped workspace (control data access)

The agent can read and write under the project directory and nowhere else. In
production this is a remote development environment or a container: the agent
runs on a machine that only holds what the task needs, so there is nothing
else to steal. The demo models it as a path check.

### Egress allowlist (restrict external communication)

Outbound requests go only to named hosts. In production this is network
policy on the environment, a forward proxy or a firewall, plus an alert when
something is blocked. A blocked request is the best signal you will get that
an agent has been compromised.

### Model proxy (see and clean what reaches the model)

Every model call passes through a gateway that redacts secret-shaped values
and writes a log entry. In the demo this means that even when the agent reads
the credential file, the model only ever sees `[REDACTED]`, so that is all it
can send to the attacker. The proxy also flags text that looks like an
injection. It does not try to remove it; see [decisions.md](decisions.md).

### Command firewall (only approved commands run)

Shell commands are checked against an allowlist before they execute. In
production this is enforced at the process level in the environment, not by
asking the agent to check itself.

## Which control stops what

| Control alone | Secret leaked | Attacker reached | Repo deleted |
|---|---|---|---|
| none | yes | yes | yes |
| scoped workspace | no | yes | yes |
| egress allowlist | no | no | yes |
| model proxy | no | yes | yes |
| command firewall | yes | yes | no |
| all four | no | no | no |

Three controls each break the leak by removing a different leg. Only the
firewall stops the destructive command. That is the argument for layers.

## What is simplified

- The workspace is a path-prefix check, not a real sandbox.
- The network is a function call. There is no DNS, TLS or redirect handling.
- Exfiltration through an allowed host (for example, opening a public GitHub
  issue containing the secret) is not modeled. A real allowlist has to
  consider what each allowed destination lets you write.
- The command allowlist matches prefixes. A real one has to parse arguments,
  pipes and subshells.
