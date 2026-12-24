# Orchestrating one research round

Run from the root of a Git checkout on Linux or macOS with Python 3.11+. The runner prepares a draft, an adversarial review in a fresh session and a revision that addresses the review. The default task is the open common-section problem for fourfolds in [the handoff](claude-handoff.md).

| Mode | Draft | Review | Revision |
| --- | --- | --- | --- |
| `claude` | Claude | Claude | Claude |
| `chatgpt` | ChatGPT via Codex | ChatGPT via Codex | ChatGPT via Codex |
| `hybrid` | Claude | ChatGPT via Codex | Claude |

The reviewer sees the draft. Separate sessions provide a second pass, with possible shared mistakes. All results remain unrefereed. The runner has no proof-acceptance step.

## Manual sessions

Choose one command. These commands create prompt files locally and make zero model calls.

```sh
python3 tools/orchestrate.py --mode claude
python3 tools/orchestrate.py --mode chatgpt
python3 tools/orchestrate.py --mode hybrid
```

1. Open the printed folder under `.hodge-runs/`. Attach `1-draft.prompt.md` in a fresh session with the indicated provider and ask it to complete the enclosed task. Save its answer as UTF-8 Markdown in `1-draft.md`.
2. Run the printed `python3 tools/orchestrate.py --resume RUN_ID` command, substituting the folder name. Give `2-review.prompt.md` to the reviewer in a fresh session. Save `2-review.md`.
3. Resume again for `3-revision.prompt.md`. Save `3-revision.md` and resume once more to check completion. Use the actual model available in the app and record any difference from the requested settings in your note.

## Signed-in command-line sessions

Install the CLI for each selected provider on the execution host. For Claude use Claude Code 2.1.354 or newer with a Claude plan login. For ChatGPT use a recent Codex with ChatGPT login. Check `claude auth status`, `codex login status` and model access there. The runner checks sign-in for all remaining providers before generating. Use a clean subscription environment with API credentials and provider overrides unset. Disable paid overage in the provider account if desired. CLI usage counts toward account limits. See [Claude plan usage](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan), [Claude model settings](https://code.claude.com/docs/en/model-config) and [Codex usage](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-chatgpt-and-codex).

Add `--execute` to a mode or resume command to run the remaining stages. A new round makes at most three generation calls, each with a one-hour process timeout. The default model IDs are `claude-opus-5-6` and `gpt-6-astra` with high effort. Choose IDs supported by your account. For example, with access to GPT-6.3 Astra:

```sh
python3 tools/orchestrate.py --mode hybrid --execute \
  --claude-model claude-opus-5-6 --codex-model gpt-6.3-astra --effort xhigh
```

Use `--task "Check the marked-node pairing in dimension four"` for a narrower question. Each CLI starts in a fresh temporary directory. Claude built-in tools are disabled and Codex runs in a read-only sandbox. The research context comes from the committed versions of the handoff, first jets, marked circuits and detection in families at HEAD. Review those inputs and the task before sharing. Hybrid mode sends the draft to OpenAI and the critique back to Anthropic. Keep private data out of prompts and answers.

## Model selection and refusals

The manifest records the requested model. When using the web app, record the model shown on the actual answer, including any automatic switch. A CLI refusal can be a false positive on legitimate algebraic geometry. Keep the affected stage pending and use the provider's feedback channel. Do not treat a refusal as a research result. See [Anthropic's explanation of Opus model switching and feedback](https://support.claude.com/en/articles/16049681-why-claude-switched-models-in-your-conversation-with-opus-models).

## Review and recovery

Each run has a unique directory with a manifest, frozen context, prompts and successive answers. Git ignores the directory. Resume with its ID to reuse the original settings and completed stages. You can switch between manual and CLI execution at any stage. An interrupted provider call may have consumed usage. Inspect the last prompt before explicitly retrying. Changing an earlier answer after generating its successor prompt requires a fresh run.

Check mathematical claims against the source texts. Run the [arithmetic controls](../CLAUDE.md) separately. Promote only reviewed material to a new note under `research/` with the source commit, actual models, precise hypotheses, checks and unresolved steps. The runner only prepares drafts. A Git-enabled Claude session may independently review and publish substantive progress on `research/claude` under the [publication instructions](../CLAUDE.md#publish-substantive-progress).

For offline regression tests run `python3 tools/test_orchestrate.py`.
