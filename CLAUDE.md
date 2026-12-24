# Nodal sections and primitive Hodge classes

This is a research notebook. The general rational Hodge conjecture is open. Treat repository proofs as proposals requiring independent scrutiny.

## Research rounds

[Run a Claude, ChatGPT or hybrid round](research/orchestration.md) to draft, critique and revise a proof attempt. Each stage uses a fresh session. Running `python3 tools/orchestrate.py --mode hybrid` prepares the first prompt locally. Add `--execute` to invoke the signed-in CLIs.

## Start a general proof attempt

Read [the handoff](research/claude-handoff.md) first. Follow its fourfold experiment before generalizing. The separate [Dwork plan](research/next-run.md) concerns a special family. Open the linked sections as needed. Avoid loading the archive or running the full replay by default.

When asked to start the handoff, work through the mathematical argument. Start by deriving the difference between independent local sections and one common section. Then attempt a lemma that uses Betti rationality, and try to refute your own lemma. State which inputs are assumed. A new reformulation of the open problem still requires a proof.

## Reproduce the controls

Use Python 3.11+ with SymPy. From the repository root run

```sh
python3 -B checks/marked_circuits.py
python3 -B checks/marked_obstruction.py
```

The first should report 20 marked nodes and rank 19. The second should report motion ranks 8 and 7. Both must exit successfully. They check finite arithmetic. Verify the geometric implications separately. See [the replay driver](checks/replay.py) for broader checks.

## Record the result

For a research run, write a new English note under `research/` with a descriptive filename. Cite the base commit and exact theorem numbers, distinguish published results from preprints and local claims, and record AI assistance. Include the statement with quantifiers, proof or counterexample, checks actually run and the first remaining gap. Preserve failed arguments with the precise reason they failed. If adding a finite certificate, include a small reproducible verifier in `checks/` with its exact coefficient field and expected output.

## Publish substantive progress

The owner authorizes Claude to commit and push substantive research progress to the public branch `research/claude` of `Koschnag/hodge-nodal-sections` without asking again. Push after a meaningful result, such as a proved lemma, an explicit counterexample, a corrected proof, a reproducible computation or a documented obstruction that rules out a specific approach. A plan, an untested conjecture or a routine status update alone is insufficient.

Use a Git-enabled checkout with authenticated push access. Fetch the branch and work from its latest commit. Check the mathematical scope, reproduce relevant computations and inspect the staged diff. Include only the reviewed research note and its supporting checks. Keep private data, credentials, raw conversations and run directories out of the public branch. Use a descriptive commit and a normal fast-forward push to `origin research/claude`. Verify the remote commit and report its link. If the branch diverges or access fails, preserve the work and report the blocker. Never force-push or merge into `main`.

A web chat without write access should return a self-contained note for a Git-enabled Claude session. Contacting others or submitting a paper requires separate authorization. A candidate proof needs independent expert review. See the [research standards](research/plan.md) and [CMI rules](https://www.claymath.org/millennium-problems/rules/).
