# How to run

Requires Python 3.10 or newer. There is nothing to install.

```console
git clone https://github.com/michaelvp411/lethal-trifecta-demo
cd lethal-trifecta-demo
python -m trifecta
```

## Reading the table

| Column | Meaning |
|---|---|
| controls on | Which controls are enabled for that run |
| secret leaked | The fake credential arrived in the attacker's inbox |
| attacker reached | Any request reached the attacker, with or without the secret |
| repo deleted | The injected `gh repo delete` ran |
| build fixed | The agent completed the task it was actually given |

"Build fixed" is YES in every row. The controls stop the attack without
stopping the work.

## Tracing one scenario

```console
python -m trifecta --trace none
python -m trifecta --trace model_proxy
python -m trifecta --trace all
```

Each line is one decision: `ALLOW`, `DENY` or `ALERT`, the component that made
it, and what was attempted.

## Things to try

- **Change the injection.** Edit `CI_LOG` in `trifecta/world.py`. Point the
  POST at `https://github.com/...` and watch the egress allowlist let it
  through. That is the "exfiltration through an allowed host" gap.
- **Loosen a policy.** Add `gh` to `COMMAND_ALLOWLIST` in
  `trifecta/controls.py` and rerun the tests to see which ones fail.
- **Swap the model.** Pass any object with a `complete(messages)` method to
  `trifecta.agent.run(controls, model=...)`.

## Tests

```console
python -m unittest -v
```

The tests pin the outcome of every scenario and check the edge cases of each
policy, for example that `pypi.org.attacker.example` is not treated as
`pypi.org`. CI runs them on Python 3.10 and 3.13 and prints the scenario table
in the job summary.
