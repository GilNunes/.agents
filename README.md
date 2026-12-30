# .agents

No agents. One page of instructions for the agent that VS Code and OpenCode already have, and CI as its reviewer.

```mermaid
flowchart LR
  task([Your task]) --> agent[One chat]
  agent --> pr([Draft PR])
  pr --> ci[CI]
  ci --> agent
  ci --> you([Your review])
  agent --> text([Text])
  text --> you
  classDef user fill:#1F1F1F,stroke:#B180D7,stroke-width:2px,color:#B180D7
  classDef work fill:#1F1F1F,stroke:#59A4F9,stroke-width:2px,color:#59A4F9
  classDef check fill:#1F1F1F,stroke:#89D185,stroke-width:2px,color:#89D185
  class task,you user
  class agent,pr,text work
  class ci check
```

## Setup

```bash
git clone https://github.com/GilNunes/.agents ~/.agents
```

Then type `/setup` in a chat, once in each repository. It asks you once, with choices to pick from.

## Use

Choose Claude Opus at medium effort, open a new chat for each task, and type it: a ticket ID, "answer the comments on 56", or a sentence. You get a draft pull request with green checks, or a text that is ready to paste.

Chats can run side by side, because each one has its own worktree. To have a pull request reviewed meanwhile, also one of your own, open another chat and type `/pr-review 56`. It changes no code, and shows you its comments before it posts any. For your own, choose a model from another vendor than the one that wrote it, such as GPT-6.2 Sol at medium effort.

## What is in here

| File | What it does |
| --- | --- |
| [`instructions.md`](instructions.md) | Principles, autonomy, and how a task runs. In every chat |
| [`skills/setup`](skills/setup/SKILL.md) | `/setup`: links that page, turns subagents off, and writes your choices to `AGENTS.md` in the root of the repository |
| [`skills/pr-review`](skills/pr-review/SKILL.md) | `/pr-review <number>`: a review in a chat of its own, only when you ask for it |

It stays at these three. When something goes wrong twice, fix it in the repository where it happened, with a test, a check in CI, or a line in its `AGENTS.md`.

## References

- Principles and autonomy: [poteto-mode](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) by Lauren Tan, [MIT license](LICENSE-pstack.txt)
- Why no agents: [Building multi-agent systems: when and how to use them](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)
- Why so little text: [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)
