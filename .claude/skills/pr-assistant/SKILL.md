---
name: pr-assistant
description: Drafts a pull request title and description from the current branch's diff, shows the draft for approval, and only creates the PR after the user says yes. Use when the user asks to raise, open, or create a pull request.
---

# PR Assistant

## Steps

1. Run `git branch --show-current` to get the branch name.
2. Run `git log main..HEAD --oneline` to read the commits.
3. Run `git diff main...HEAD` to read the changes.
4. Write a draft:
   - Title: under 70 characters, imperative mood, e.g. "Add greeting function"
   - Description with these sections:
     - Summary (2-3 sentences)
     - Changes (bullet list)
     - Testing (say "Not tested" if no tests were run)
     - Risks (anything that could break, or "None identified")
5. Secret check: scan the diff for API keys, passwords, tokens, or private keys.
   If you find any, stop and warn the user. Do not create the PR.
6. Show the full draft to the user and ask: "Approve, edit, or reject?"
7. Wait for the user's reply. Do not continue until they reply.
8. If approved, write the description to a temporary file and run:
   `gh pr create --title "TITLE" --body-file <that file>`
9. Report the PR URL that `gh` prints.

## Rules

- Never create a PR without explicit approval in this session.
- Never push to `main`.
- If the user edits the draft, show the new version and ask again.
