# .agents

Global agents for the VS Code Agents window that take a ticket, a defect, or a pull request to a verified result in any repository. The pattern is [Orchestrator-subagent with a Generator-verifier loop](https://claude.com/resources/articles/multi-agent-coordination-patterns): Claude Opus does the work, GPT-6.2 Sol has to accept it, and nothing leaves your machine until you ask for it.

```mermaid
flowchart LR
  feature([Feature]) --> orc[Orchestrator] --> gen[Generator] <--> ver[Verifier] --> you([Your review]) --> pr([PR or comment])
  defect([Defect]) --> orc
  comments([PR comments]) --> orc
  review([PR review]) --> ver
  classDef user fill:#1F1F1F,stroke:#B180D7,stroke-width:2px,color:#B180D7
  classDef orchestrator fill:#1F1F1F,stroke:#59A4F9,stroke-width:2px,color:#59A4F9
  classDef generator fill:#1F1F1F,stroke:#89D185,stroke-width:2px,color:#89D185
  classDef verifier fill:#1F1F1F,stroke:#D18616,stroke-width:2px,color:#D18616
  class feature,defect,comments,review,you user
  class orc,pr orchestrator
  class gen generator
  class ver verifier
```

## Setup

For VS Code:

```bash
ln -sf ~/.agents/agents/*.agent.md ~/.copilot/agents/
```

Per repository, in a session on `{repo path}/<repo>` with **Branch** and the **orchestrator** agent, like every later session:

- `/setup` writes `{repo path}/<repo>/.agents/`, with `repo.md` as the entry point. Then you correct what is wrong.
- `/setup dry-run` leaves the repository as it is, and ends with a report without project names for improving this baseline.
- Each ticket or PR gets its own worktree in `{repo path}/<repo>.worktrees/`, and the session moves there.

### Daily usage

| Activity | Type | Agent responsible | Uses |
| --- | --- | --- | --- |
| Develop a feature from a ticket | `/feature <ticket>` | Generator, Verifier | Jira ticket, worktree, `dev` gate, commit template |
| Find the root cause of a defect and triage it | `/defect <ticket>` | Generator, Verifier | Jira ticket, DLT log pattern, `known-issues.md`, Git history |
| Triage a defect and fix it | `/defect <ticket> fix` | Generator, Verifier | The same, plus the reproduction as a test, `dev` gate, commit template |
| Answer the comments on your PR | `/pr-comments <PR>` | Generator, Verifier | Open threads, original ticket, worktree, `dev` gate, reply template |
| Review a PR at gate and intent level | `/pr-review <PR>` | One Verifier per level | Gate: PR merged into its base, `dev` gate. Intent: original ticket |
| Run every gate, not only `dev` | any of these with `full` | Verifier | All CI jobs that can run here, such as Zuul `check` and `gate` |
| Ask for a change | feedback on a line in **Changes**, or a message | Generator, Verifier | Your words, the same worktree |
| Create the PR | `create the PR` | Orchestrator | PR template, `git push`, code host |
| Comment on the ticket or answer on the PR | `comment on the ticket`, `reply to 1 and 3` | Orchestrator | Defect comment and reply templates, Jira, code host |
| Confirm a known issue with low confidence | `add it` | Orchestrator | `known-issues.md`, confidence and threshold in percent |
| Ask how code works | `/how <question>` | Orchestrator, `explore` | Code |
| Ask why it is that way | `/why <question>` | Orchestrator | Git history, PRs, tickets |
| Check what it understood | `/in-your-own-words` | Orchestrator | This chat |
| Write or review documentation | `/technical-writing <file>` | Orchestrator | Diátaxis, Google style, Simplified Technical English |
| Animate an SVG, a scroll effect, or a page change | `/ux-web-animation <what>` | Generator, Verifier | Guides for SVG, CSS, GSAP, Lottie, and reduced motion |
| Animate a menu, a dialog, or a button | `/ux-better-motion <what>` | Generator, Verifier | Exact durations, easings, and distances |
| Polish surfaces and icons | `/ux-better-ui <what>` | Generator, Verifier | Exact radii, shadows, and icon states |
| Build an interaction, such as loading or a gesture | `/ux-interaction-design <what>` | Generator, Verifier | Patterns in React and CSS |
| Check how easy a screen is to use | `/ux-usability-foundations <screen>` | Orchestrator | Usability principles, checklists, anti-patterns |

## References

- **Patterns:** [Multi-agent coordination patterns](https://claude.com/resources/articles/multi-agent-coordination-patterns), [Building multi-agent systems: when and how to use them](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)
- **Principles, autonomy, `/how`, `/why`, `/in-your-own-words`, `/technical-writing`:** [poteto-mode](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, [MIT license](LICENSE-pstack.txt)
- **HTML and SVG, `/ux-...`:** [better-ui and better-motion](https://github.com/jakubkrehel/skills) by Jakub Krehel, [interaction-design](https://github.com/wshobson/agents/tree/main/plugins/ui-design/skills/interaction-design) by Seth Hobson, [ux-usability-foundations](https://github.com/hueyexe/frontend-agent-skills/tree/main/ux-usability-foundations) by hueyexe, [web-animation-skills](https://github.com/iart-ai/web-animation-skills) by iart.ai, [MIT licenses](LICENSE-ux.txt)
- **VS Code:** [Agents window](https://code.visualstudio.com/docs/agents/run/agents-window), [custom agents](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference), [subagents](https://code.visualstudio.com/docs/agents/run/subagents), [skills](https://code.visualstudio.com/docs/agent-customization/agent-skills), [worktrees](https://code.visualstudio.com/docs/agents/run/worktrees), [approvals](https://code.visualstudio.com/docs/agents/run/approvals), [MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- **Gates:** Zuul's [project](https://zuul-ci.org/docs/zuul/latest/config/project.html), [job](https://zuul-ci.org/docs/zuul/latest/config/job.html), and [gating](https://zuul-ci.org/docs/zuul/latest/gating.html) documentation
- **Verification by another model:** [Three Agents Are Not Three Verifiers](https://neurips.cc/virtual/2026/171491), [When Does a Second Model Help?](https://arxiv.org/pdf/2610.01471), [What Do Explanations and Fixes Add to LLM Code Review?](https://arxiv.org/pdf/2611.39209), [Is Agentic Code Review Helpful?](https://arxiv.org/abs/2607.03316)
- **Root cause and context files:** [LLM reasoning failures in cloud root cause analysis](https://uwaterloo.ca/waterloo-intelligent-systems-engineering-lab/projects/llm-reasoning-failures-cloud-root-cause-analysis), [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)
- **Jira and skills:** [Atlassian's MCP server](https://github.com/atlassian/atlassian-mcp-server), [Agent Skills](https://agentskills.io)
