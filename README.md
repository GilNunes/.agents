# .agents

Global agents for the VS Code Agents window that take a ticket, a defect, or a pull request to a verified result in any repository. The pattern is [Orchestrator-subagent with a Generator-verifier loop](https://claude.com/resources/articles/multi-agent-coordination-patterns): Claude Opus does the work, GPT-6.2 Sol has to accept it, and nothing leaves your machine until you ask for it.

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 300, "nodeSpacing": 14, "rankSpacing": 26, "padding": 10}}}%%
flowchart LR
    input["`**You**
    feature ticket
    defect ticket
    PR comments
    PR review`"]
    o["`**Orchestrator**
    criteria, worktree`"]
    g["`**Generator**
    code, cause, replies`"]
    v["`**Verifier**
    gate and intent`"]
    y(["`**You**
    review, PR, comment`"])

    input --> o --> g --> v --> y
    v -- REJECT --> g
    o -. PR review .-> v

    classDef you fill:#8250df,stroke:#8250df,color:#ffffff
    classDef orchestrator fill:#0969da,stroke:#0969da,color:#ffffff
    classDef generator fill:#1a7f37,stroke:#1a7f37,color:#ffffff
    classDef verifier fill:#bc4c00,stroke:#bc4c00,color:#ffffff
    class input,y you
    class o orchestrator
    class g generator
    class v verifier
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

## References

- **Patterns:** [Multi-agent coordination patterns](https://claude.com/resources/articles/multi-agent-coordination-patterns), [Building multi-agent systems: when and how to use them](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)
- **Principles, autonomy, `/how`, `/why`, `/in-your-own-words`, `/technical-writing`:** [poteto-mode](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, [MIT license](LICENSE-pstack.txt)
- **VS Code:** [Agents window](https://code.visualstudio.com/docs/agents/run/agents-window), [custom agents](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference), [subagents](https://code.visualstudio.com/docs/agents/run/subagents), [skills](https://code.visualstudio.com/docs/agent-customization/agent-skills), [worktrees](https://code.visualstudio.com/docs/agents/run/worktrees), [approvals](https://code.visualstudio.com/docs/agents/run/approvals), [MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- **Gates:** Zuul's [project](https://zuul-ci.org/docs/zuul/latest/config/project.html), [job](https://zuul-ci.org/docs/zuul/latest/config/job.html), and [gating](https://zuul-ci.org/docs/zuul/latest/gating.html) documentation
- **Verification by another model:** [Three Agents Are Not Three Verifiers](https://neurips.cc/virtual/2026/171491), [When Does a Second Model Help?](https://arxiv.org/pdf/2610.01471), [What Do Explanations and Fixes Add to LLM Code Review?](https://arxiv.org/pdf/2611.39209), [Is Agentic Code Review Helpful?](https://arxiv.org/abs/2607.03316)
- **Root cause and context files:** [LLM reasoning failures in cloud root cause analysis](https://uwaterloo.ca/waterloo-intelligent-systems-engineering-lab/projects/llm-reasoning-failures-cloud-root-cause-analysis), [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)
- **Jira and skills:** [Atlassian's MCP server](https://github.com/atlassian/atlassian-mcp-server), [Agent Skills](https://agentskills.io)
