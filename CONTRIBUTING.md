# Add one example from GitHub

Write a short, invented quote in any language. You only need a GitHub account. For your own example, you can open a pull request (PR) without claiming an issue.

1. Sign in and [create a file in cases](https://github.com/Wareeday/QuoteTrace/new/main/cases). If GitHub asks you to fork the project, accept. If you land on your fork's home page, open **cases → Add file → Create new file**.
2. Pick a new filename such as `luna-train.jsonl`. Use your GitHub username and a topic so two people can work at once.
3. Paste this line and change the quote and passage to your own example. Keep each example on one line.

```json
{"quote":"a las ocho","cite":"a","sources":{"a":"El tren sale a las ocho."},"expected":"matched"}
```

Here the train leaves at eight. If the passage said “a las nueve” instead, the quote would be `missing`. Use straight double quotes for JSON keys and strings. Write a line break inside a passage as `\n`.

| Set `expected` to | When |
| --- | --- |
| `matched` | The cited passage contains the quote. |
| `wrong_source` | The cited ID exists and only another passage contains the quote. |
| `missing` | The cited ID exists and no passage contains the quote. |
| `unknown_source` | The cited ID is absent. |

## Send your pull request

1. Select **Commit changes** or **Propose changes**, enter a short summary and save on a branch in your fork. Select **Create pull request** with `Wareeday/QuoteTrace` and `main` as the destination. If needed, open **Contribute → Open pull request** on your fork.
2. Explain the result you expect in one sentence and submit. Open **Checks → Quote checks / examples** on the PR. A first contribution may need a maintainer to approve the run. No local Python or test output is required.

If a check fails, look for your filename and line number. Edit the file on the same branch and commit again to rerun the checks. If the result looks like a bug, leave a comment explaining why. Keep your expected result.

## Working on an issue

[Pick a task](START_HERE.md) and comment on its issue so others know you're working on it. Follow the specific request there. For code changes, include how you checked the behavior. To run the suite locally with Python 3.10+, use `python -m unittest -v` from the project root.
