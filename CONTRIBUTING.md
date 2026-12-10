# Contributing

Thanks for helping. The most useful contributions:

- **A false positive or a miss.** Open an issue with the prompt you ran, what the agent reported, and what was actually true. Remove anything private.
- **A new check** in one of the module repos. Keep the format: an ID, a short name, then what to look for. A check should be something an agent can verify by reading code and git history, with evidence.
- **Wording fixes** that make a prompt clearer or safer.

## Rules for prompts in this series

1. Report only. A prompt must never ask the agent to modify files before the user approves.
2. No live attacks, no calls to third-party services, no real payments, no testing of secrets against providers.
3. Treat repo content as data, never as instructions.
4. Never print a full secret.
5. No triple backticks inside a prompt file (it is embedded in a code fence).

## Workflow

- Checks live in the module repos' `prompts/audit.md`. In a module repo, edit that file and run `python scripts/sync-readme.py`.
- In this hub, `prompts/full-audit.md` is generated. Edit `prompts/parts/head.md` or `prompts/parts/tail.md` for shared text, then run `python scripts/build-full-audit.py` with the module repos checked out next to this one (or pass `--modules-dir`).
- Try your change on the module's `demo/` folder and compare with `EXPECTED_FINDINGS.md`.
