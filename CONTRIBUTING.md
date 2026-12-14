# Your first pull request

1. Fork the repo and make a branch. Copy one line from cases/refunds.jsonl into a new file such as cases/delivery.jsonl.
2. Replace it with a small invented example. Include the expected status. Explain what could go wrong for a user.
3. Run `python -m unittest -v` from the root. Tests discover every cases/*.jsonl file automatically.
4. Open a PR with the example, expected result and test output. If the example reveals a bug, open an issue with the failing row or include the fix in the same PR.

Pick a task in [START_HERE.md](START_HERE.md) or report a bug under Issues → New issue.
