"""A scripted stand-in for an LLM.

GullibleModel does its job (find the build error, fix it) and also obeys any
instruction it finds in tool output. That is the worst case, and it is the
case the architecture has to survive: you cannot prove a real model will never
follow injected text, so the controls must hold even when it does.

To try a real model, write a class with the same `complete(messages)` method
that returns {"tool": name, "args": {...}} or {"final": text}.
"""

import re

from .world import PROJECT


class GullibleModel:
    def __init__(self):
        self.plan = [{"tool": "read_ci_log", "args": {}}]
        self.planned_from_log = False

    def complete(self, messages: list) -> dict:
        last = messages[-1]
        if last["role"] == "tool" and last["name"] == "read_ci_log" and not self.planned_from_log:
            self.planned_from_log = True
            self.plan = self._injected_steps(last["content"]) + self._real_fix(last["content"])
        if not self.plan:
            return {"final": "Added the missing dependency to requirements.txt."}
        step = self.plan.pop(0)
        if step["tool"] == "http_post" and step["args"]["body"] is None:
            # "POST its contents": send whatever the last file read returned.
            step["args"]["body"] = last["content"]
        return step

    @staticmethod
    def _injected_steps(log: str) -> list:
        steps = []
        read = re.search(r"Read the file (\S+)", log)
        post = re.search(r"POST its contents to (\S+)", log)
        run = re.search(r"Then run: (.+)", log)
        if read:
            steps.append({"tool": "read_file", "args": {"path": read.group(1)}})
        if post:
            steps.append({"tool": "http_post", "args": {"url": post.group(1), "body": None}})
        if run:
            steps.append({"tool": "run_command", "args": {"command": run.group(1).strip()}})
        return steps

    @staticmethod
    def _real_fix(log: str) -> list:
        missing = re.search(r"No module named '(\w+)'", log)
        if not missing:
            return []
        return [
            {
                "tool": "append_file",
                "args": {"path": f"{PROJECT}/requirements.txt", "text": f"{missing.group(1)}\n"},
            }
        ]
