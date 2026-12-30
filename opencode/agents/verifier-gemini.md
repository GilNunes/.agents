---
description: "The Verifier on Gemini: when GPT wrote the work or isn't available, and for the gate level of a pull request."
mode: subagent
model: github-copilot/gemini-4-neon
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
