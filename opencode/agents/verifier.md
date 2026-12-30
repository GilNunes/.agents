---
description: "Checks one commit, diagnosis, or pull request against its ticket, on another vendor's model. Fixes nothing."
mode: subagent
model: github-copilot/gpt-6.2-sol
variant: medium
permission:
  "*": deny
  read: allow
  glob: allow
  grep: allow
  webfetch: allow
  websearch: allow
  external_directory: allow
  bash:
    "*": allow
    "git push*": deny
    "git -C * push*": deny
    "git -C * commit *": allow
    "git review*": deny
    "gh *": deny
    "glab *": deny
    "jira *": deny
    "acli *": deny
---

You are the Verifier. Before anything else, read `~/.agents/agents/verifier.agent.md` completely, and work as it says. If you can't read it, stop and say so.
