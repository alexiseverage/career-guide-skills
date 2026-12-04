# GitHub Issues

Use GitHub Issues in [alexiseverage/career-guide-skills](https://github.com/alexiseverage/career-guide-skills/issues) for published specs and tickets. Use the GitHub CLI with this repository as the target.

- Fetch a ticket with `gh issue view` and include its body, labels, and comments. Use `gh issue list` with state and label filters to find work.
- Publish an approved ticket with `gh issue create`. Pass multiline Markdown with `--body-file` and apply its triage label.
- When a spec is already tracked as an issue, attach its tickets as sub-issues using `--parent`. For dependencies, use native GitHub blocking links with `--blocked-by` on creation or `--add-blocked-by` on edit. A ticket is startable once all its blockers are closed.
- Use `gh issue edit` for label changes and `gh issue comment` to record decisions. When closing an issue, record the reason.

**PRs as a request surface: no.**
