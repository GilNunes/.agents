# .agents

Global agents for the VS Code Agents window that take a ticket, a defect, or a pull request to a verified result in any repository. The pattern is [Orchestrator-subagent with a Generator-verifier loop](https://claude.com/resources/articles/multi-agent-coordination-patterns): the model that verifies comes from another vendor than the model that did the work, and nothing leaves your machine before you accept it.

![You give a ticket or a pull request. The Orchestrator writes the criteria and creates the worktree. The Generator does the work. The Verifier checks gate and intent: REJECT goes back to the Generator, three attempts at most, and ACCEPT goes on. You check the outbox, and the Orchestrator sends it. A review of a pull request skips the Generator.](images/process.svg)

## Artifacts

![Location, artifact, and purpose. The three agents and the skills are in ~/.agents. What /setup writes for one repository is in /home/mainrepo/.agents: repo.md, known-issues.md, and only if the repository has no equivalent, templates and the gate and worktree commands. The record of a ticket is in tickets/ below it. The worktrees are in /home/mainrepo.worktrees.](images/artifacts.svg)

## Setup

Per machine:

- Install the agents:

  ```bash
  git clone https://github.com/GilNunes/.agents ~/.agents
  mkdir -p ~/.copilot/agents
  ln -sf ~/.agents/agents/*.agent.md ~/.copilot/agents/
  ```

- Connect Jira with **MCP: Add Server**, and your code host with its command line tool, such as `gh auth login`.
- Make VS Code ask before a push or a post, in the user settings. **Allow all** in a session overrides it:

  ```json
  "chat.tools.terminal.autoApprove": {
    "/^git\\b.*\\bpush\\b/": false,
    "/^(gh|glab)\\b.*\\b(api|close|comment|create|edit|merge|note|review)\\b/": false
  },
  "chat.permissions.assisted.instructions":
    "Ask me before every push, pull request, comment, reply, and ticket change."
  ```

Per repository, in a session on the main clone with **Branch** and the **orchestrator** agent, like every later session:

- `/setup` finds the gates, templates, and sources of the repository, and writes `repo.md` with everything that it points to. Then you correct what is wrong.
- `/setup dry-run` leaves the repository as it is, and ends with a report without project names for improving this baseline.

### Daily usage

| Activity | Type | Agent responsible | Uses |
| --- | --- | --- | --- |
| Develop a feature from a ticket | `/feature projdev-123` | Generator, Verifier | Jira ticket, worktree, `dev` gate, commit and PR templates |
| Find the root cause of a defect and triage it | `/defect projdev-124` | Generator, Verifier | Jira ticket, DLT log pattern, `known-issues.md`, Git history, defect comment template |
| Triage a defect and fix it | `/defect projdev-124 fix` | Generator, Verifier | The same, plus the reproduction as a test, `dev` gate, commit and PR templates |
| Answer the comments on your PR | `/pr-comments 56` | Generator, Verifier | Open threads, original ticket, worktree, `dev` gate, reply template |
| Review a PR at gate and intent level | `/pr-review 56` | One Verifier per level | Gate: PR merged into its base, `dev` gate. Intent: original ticket |
| Run every gate, not only `dev` | any of these with `full` | Verifier | All CI jobs that can run here, such as Zuul `check` and `gate` |
| Send the result | `send it` or `send 1 and 3` | Orchestrator | Outbox, `git push`, code host, Jira |
| Confirm a known issue with low confidence | `add it` | Orchestrator | `known-issues.md`, confidence and threshold in percent |
| Ask how code works | `/how <question>` | Orchestrator, `explore` | Code |
| Ask why it is that way | `/why <question>` | Orchestrator | Git history, PRs, tickets |
| Check what it understood | `/in-your-own-words` | Orchestrator | This chat |
| Write or review documentation | `/technical-writing <file>` | Orchestrator | Diátaxis, Google style, Simplified Technical English |

## References

- **Patterns:** [Multi-agent coordination patterns](https://claude.com/resources/articles/multi-agent-coordination-patterns), [Building multi-agent systems: when and how to use them](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)
- **Principles, autonomy, `/how`, `/why`, `/in-your-own-words`, `/technical-writing`:** [poteto-mode](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, [MIT license](LICENSE-pstack.txt)
- **VS Code:** [Agents window](https://code.visualstudio.com/docs/agents/run/agents-window), [custom agents](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference), [subagents](https://code.visualstudio.com/docs/agents/run/subagents), [skills](https://code.visualstudio.com/docs/agent-customization/agent-skills), [worktrees](https://code.visualstudio.com/docs/agents/run/worktrees), [approvals](https://code.visualstudio.com/docs/agents/run/approvals), [MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- **Gates:** Zuul's [project](https://zuul-ci.org/docs/zuul/latest/config/project.html), [job](https://zuul-ci.org/docs/zuul/latest/config/job.html), and [gating](https://zuul-ci.org/docs/zuul/latest/gating.html) documentation
- **Verification by another model:** [Three Agents Are Not Three Verifiers](https://neurips.cc/virtual/2026/171491), [When Does a Second Model Help?](https://arxiv.org/pdf/2610.01471), [What Do Explanations and Fixes Add to LLM Code Review?](https://arxiv.org/pdf/2611.39209), [Is Agentic Code Review Helpful?](https://arxiv.org/abs/2607.03316)
- **Root cause and context files:** [LLM reasoning failures in cloud root cause analysis](https://uwaterloo.ca/waterloo-intelligent-systems-engineering-lab/projects/llm-reasoning-failures-cloud-root-cause-analysis), [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)
- **Jira and skills:** [Atlassian's MCP server](https://github.com/atlassian/atlassian-mcp-server), [Agent Skills](https://agentskills.io)
