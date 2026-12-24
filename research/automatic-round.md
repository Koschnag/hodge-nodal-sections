# Autonomous research rounds

Run one focused, self-contained research pass per scheduled session. Use the latest commit of the public branch `research/claude`. Read [the publication rules](../CLAUDE.md#publish-substantive-progress) and [the research handoff](claude-handoff.md). Use the most recent substantive note and its remaining gap as the next starting point. Check recent commits to avoid repeating an already tested approach.

Read [nodal link norms §§1–9](nodal-link-norms.md) and its [exact checks](../checks/nodal_link_norms.py) in light of [the cubic degree obstruction](cubic-degree-obstruction.md) and [the elliptic norm estimate](elliptic-norm-bound.md). The first scheduled pass should address the last question in §9. Can a nodal section in $|\mathcal O_X(3)|$ of a smooth cubic fourfold support a circuit with a primitive relation entry $|n_x|\ge2$? Check minimal dependence and the actual primitive integral normalization. A local multiple branch alone does not establish a global circuit. If this path stalls, try an explicit bound for $\|n\|^2$ or a precise obstruction to the marked extension. Relate each result to the general conjecture only to the extent justified.

## Review and escalation

Use Opus 5.6 at extra-high effort for the main pass. Ask a fresh read-only `hodge-referee` for adversarial review of a candidate result. If the referee finds a substantive gap, the proof is disputed, or a decisive inference requires a more capable model, ask `hodge-escalation` once for independent analysis by Fable 5.2. If the repository agents were not loaded at session start, use the Agent tool with the corresponding model aliases `opus` and `fable` and the same review instructions. Use the stronger model for the hard inference, then revise and verify the result. Inspect the actual model recorded by the runtime when available. Model selection is a request, and the platform may apply its own availability or safeguard rules.

Start each scheduled session on the configured Opus 5.6 model. If the main session switches to an older model, record the change. At the next distinct review stage, request the fresh `hodge-referee` with its pinned Opus 5.6 model even if the primary session is still on 5.5. Pass only the candidate argument and relevant sources. Respect any refusal or fallback in that review. Do not retry the same blocked request, restart a running session or spend extra usage just to change its model. Report the actual model if known and distinguish a requested model from a confirmed one.

If the stronger review is unavailable or inconclusive, retain only the conclusions you can justify. Do not retry a safeguard refusal in a loop. A repeated gap, a routine status update, or an unverified claim does not justify a public commit. If blocked, record the precise blocker in the run summary.

## Publication

Follow the branch policy in CLAUDE.md. Use a new note under `research/` and include any necessary exact verifier under `checks/`. Cite the predecessor, explain the new argument, record the review outcome and end with the next precise question. Run the relevant checks and inspect the staged diff. Publish only substantive progress by ordinary fast-forward push to `research/claude`. Never open a pull request or merge into the default branch. Report the resulting commit link or the exact reason no push occurred.
