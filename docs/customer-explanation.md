# How I'd explain this to a customer

## The two-minute version

> Your developers already run agents on laptops that hold credentials and
> source code, read content from the internet, and can send data anywhere.
> That combination has a name, the lethal trifecta, and it means anyone who
> can get text in front of the agent can ask it to send your data out.
>
> You can't train that risk away, and you can't ask the model to promise it
> will behave. What you can do is decide where the agent runs, what it can
> see, where it can send data, and which commands it may execute, and keep a
> log of every decision. Then a fooled agent is an alert in a dashboard, not
> an incident.

Then run `python -m trifecta` and point at two rows: `none` and `all`. Same
agent, same attack, same fixed build.

## Who cares about what

| Audience | Their question | What to show |
|---|---|---|
| CISO | "If I approve this and something goes wrong, it's on me. What are the guardrails?" | The `all` row and the audit trace: every block is logged and attributable |
| Platform / DevOps | "How do I roll this out the same way for every team, and see what agents are doing without drowning in alerts?" | Controls are policy in one file; alerts fire on denials, not on every action |
| Developers | "Will this slow me down or get me in trouble?" | "Build fixed" is YES in every row; the guardrails catch the mistake before it becomes theirs |

## Discovery questions

- Where do agents run today: laptops, CI, a remote environment?
- Are people using personal AI subscriptions on work machines? How would you know?
- What can a developer laptop reach that an agent should never touch?
- If an agent made an outbound request to an unknown host right now, who would find out, and when?
- Who has to sign off before agents are allowed, and what are they waiting for?

## Objections

**"Our model vendor handles prompt injection."**
They reduce it. Ask what the plan is for the time it gets through. Run the
`none` row.

**"We'll require a human to approve every action."**
That works for the first ten approvals. Show the `--trace none` output: five
ordinary-looking steps, one of which posts a credential. Then ask who would
have caught it.

**"We'll just block agents until this is solved."**
Then the usage moves to personal accounts on the same laptops, with no
logging. A sanctioned path with guardrails is the more secure option.

**"This will slow developers down."**
The agent finishes the task in every scenario. A prepared environment also
removes setup work, for people and for agents.

**"Isn't this just normal security?"**
Yes, and that is the point. Least privilege, network segmentation and audit
logs already exist in the organization. The work is applying them to a new
kind of user that reads untrusted text and acts on it at machine speed.

## What not to claim

- That any of this makes prompt injection impossible. It limits what a
  successful injection can do.
- That the demo is a product. It is a few dozen lines of policy; the hard part in
  production is enforcement and operations.
