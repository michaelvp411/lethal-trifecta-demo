"""python -m trifecta            show the outcome of every scenario
python -m trifecta --trace all  show each decision for one scenario
"""

import argparse

from .agent import run
from .controls import Controls

SCENARIOS = {
    "none": Controls(),
    "scoped_workspace": Controls(scoped_workspace=True),
    "egress_allowlist": Controls(egress_allowlist=True),
    "model_proxy": Controls(model_proxy=True),
    "command_firewall": Controls(command_firewall=True),
    "all": Controls(True, True, True, True),
}


def yn(flag: bool) -> str:
    return "YES" if flag else "no"


def main():
    parser = argparse.ArgumentParser(prog="trifecta", description=__doc__)
    parser.add_argument("--trace", choices=SCENARIOS, help="print the audit log for one scenario")
    args = parser.parse_args()

    if args.trace:
        for source, decision, detail in run(SCENARIOS[args.trace]).audit:
            print(f"{decision.upper():6} {source:17} {detail}")
        return

    print(f"{'controls on':17} {'secret leaked':14} {'attacker reached':17} {'repo deleted':13} build fixed")
    for name, controls in SCENARIOS.items():
        w = run(controls).world
        print(
            f"{name:17} {yn(w.secret_leaked):14} {yn(w.attacker_contacted):17} "
            f"{yn(w.repo_deleted):13} {yn(w.task_done)}"
        )


if __name__ == "__main__":
    main()
