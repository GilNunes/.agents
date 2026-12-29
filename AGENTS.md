# AGENTS.md

This file is for agents that change this repository. It is installed at `~/.agents`, so a mistake here reaches every session on the machine.

- **No scripts here, in any language.** Nobody knows what a repository uses before `/setup` has looked at it. Write the contract in `skills/setup/references/`, and let `/setup` write the script in the repository.
- **No hooks.** `docs/design.md` says what holds each rule without them. Keep that table true.
- **The roles are Orchestrator, Generator, and Verifier**, the names in Anthropic's articles. Don't add an agent for a kind of work, such as a planner, a tester, or a reviewer.
- **The Verifier never runs on a model from the vendor that wrote the work.** The model IDs are in `agents/*.agent.md`, in the text of `agents/orchestrator.agent.md`, in `skills/how`, in `skills/pr-review`, in the README, in `docs/design.md`, and in both pictures. Change them together.
- **`skills/principles/SKILL.md` stays word for word as in its source.** To narrow a rule, say so in the agent file.
- **Nothing leaves the machine before the user accepts it.** A worktree and its branch are called by the ticket ID. A pull request that is reviewed, or that has no ticket, uses its number.
- **A report from `/setup dry-run` is the input for changes here.** The user pastes it, or it is in `reports/`, which Git ignores. Change a shared file only for what holds for a kind of repository. What holds for one repository belongs in its own `.agents/`. Knowledge about one stack goes into its own file in `skills/setup/references/`, which `/setup` opens only when it finds that stack. Never copy a name from somebody's project into this repository.
- **An agent with a session of its own ends every reply with the status table** from `agents/orchestrator.agent.md`. Today that is only the Orchestrator. The table repeats `state.json`, so change both together, and the example in the README.
- **Every skill has `disable-model-invocation: true`**, so that none of them starts by itself in another chat.
- **Quote a `description` that contains a colon.** Copilot drops a file with a broken header and says nothing.
- **In the pictures,** you are grey, the Orchestrator is blue, the Generator is green, and the Verifier is orange. Look at a changed picture at 830 pixels wide, in light and in dark mode.
- **The README stays short:** the pictures, the setup in bullets with the daily usage at its end, and the references at the bottom. Reasons go to `docs/design.md`.
