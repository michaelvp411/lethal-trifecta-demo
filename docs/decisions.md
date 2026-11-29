# Decisions & tradeoffs

## A scripted model that always falls for it

**Decision.** The model is a short Python script that follows any instruction
in tool output.

**Why.** The claim being demonstrated is about architecture: the controls hold
even when the model is fully compromised. A real model would resist this
particular injection most of the time, which would make the demo flaky and
would suggest the model is the defense.

**Cost.** It does not show how often real models are fooled. That is a
different question, and one the answer to changes with every model release.

## Simulated world, no real sandbox

**Decision.** Files, network and commands are in-memory stand-ins.

**Why.** Anyone can run it in a second, CI is deterministic, and a security
demo that touches real credentials or sends real requests is a liability.

**Cost.** It proves the logic of the policies and not the strength of an
enforcement mechanism. Real isolation depends on the container runtime,
network policy and kernel, none of which are exercised here.

## Allowlists over denylists

**Decision.** Paths, hosts and commands are denied unless listed.

**Why.** A denylist only covers attacks someone already imagined.

**Cost.** Allowlists create friction. Every new tool or host is a request to
the platform team. In practice this is the main reason rollouts stall, so the
allowlist needs an owner and a fast path for changes.

## The proxy redacts secrets but only flags injections

**Decision.** Secret-shaped values are replaced. Injection-shaped text raises
an alert and is passed through.

**Why.** Secrets have structure and can be matched. Malicious instructions are
ordinary language and can be rephrased without limit. Stripping them gives a
false sense of safety and sometimes removes legitimate content.

**Cost.** The redaction regex is simple and will miss secrets it does not
recognize. A production proxy needs a real detector, and the workspace scope
remains the stronger control because the secret is never read at all.

## Four independent switches

**Decision.** Each control can be turned on alone.

**Why.** It makes the layering argument visible in one table: which control
removes which leg, and what gets through when you rely on one.

**Cost.** Some single-control rows are unrealistic. Nobody deploys a command
firewall with no network policy.

## No dependencies

**Decision.** Standard library only, `unittest` for tests.

**Why.** The repo should still run in five years, and a reader should be able
to hold all of it in their head.

## What I would add next

- Exfiltration through an allowed host.
- A per-task credential with narrow scope, so the delete fails at the API
  even if the command runs.
- An adapter for a real model, to measure how often the injection lands.
