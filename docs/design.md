# Design record

Decided on 29 December 2026. This page gives the reasons. The [README](../README.md) says how to use the result.

## The pattern

The need is complex changes in any repository, at the same quality every time, verified by a different model, and later without a person who starts each run. Anthropic describes [five coordination patterns](https://claude.com/resources/articles/multi-agent-coordination-patterns). None of them covers all of that alone, but two of them do together.

| Pattern | Good at | For this need |
| --- | --- | --- |
| **Orchestrator-subagent** | Work that splits into clear, bounded parts | **Chosen as the frame.** Somebody has to take in a ticket, find its context, write the criteria, and own the result. The article also recommends it as the place to start. Alone, it has no role that says no. |
| **Generator-verifier** | Output that has to be right, with criteria that can be written down | **Chosen as the loop inside.** It is the only pattern with a role that rejects. Alone, it starts from criteria that somebody else has to write. |
| Agent teams | Long, independent pieces of work in parallel | Not needed. One session with its own worktree for each ticket already gives that, without a shared queue. |
| Message bus | Work that events start | Not yet. Today you start each ticket. See [Toward automation](#toward-automation). |
| Shared state | Agents that build on each other's findings | Not for coordination, because such agents can keep reacting to each other without an end. One idea is borrowed from it: the record of a ticket is a folder on disk. |

The article says that real systems often combine patterns. The names `orchestrator`, `subagent`, `generator`, and `verifier` are the article's own.

## One loop for four workflows

The agents and the loop are always the same. Only the deliverable and the criteria change.

| Workflow | The Generator delivers | The Verifier asks |
| --- | --- | --- |
| `/feature` | Commits | Does the gate pass? Does it do what the ticket asked, and nothing else? |
| `/defect` | A diagnosis, and a fix if you ask for one | Does it reproduce? Does the symptom go away without the cause, and come back with it? What else could explain it? |
| `/pr-comments` | Commits and replies | Is each comment settled everywhere? Is every statement in a reply true? |
| `/pr-review` | Nothing. The author of the pull request is the generator. | Both levels, gate and intent |

`/setup` uses the same loop. The scripts that every later verdict depends on have to pass a Verifier too.

## How the work is divided

[Building multi-agent systems](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them) gives the rules.

- **By context, not by kind of work.** A planner, a coder, a tester, and a reviewer for one change lose something at every handoff. So one Generator owns a unit with its tests and docs, and there is no agent for planning, testing, or reviewing.
- **Verification is a good boundary**, because it needs the result and the criteria, and not the history. So the Verifier's brief has no history in it.
- **Research is the other good boundary.** A long log or a wide search goes to the built-in `explore` subagent, which returns only the answer.
- **Few agents.** The article measured 3 to 10 times the tokens of a single agent. Most tickets here are one unit, with one Generator, and one Verifier for each attempt. A question gets an answer without the loop.

## What the articles warn about

| Warning | The answer here |
| --- | --- |
| The orchestrator is a bottleneck, and details get lost when results are retold. | Agents hand over files. The Verifier reads the original ticket, and not only the Orchestrator's brief. |
| A verifier is only as good as its criteria. | The criteria come before the work, and each one can fail. `/setup` writes the standing ones. |
| A verifier runs one or two tests, sees them pass, and stops. | One command runs the complete gate and ends with one line. ACCEPT needs a PASS in every row. |
| The loop doesn't converge. | Three attempts. The first REJECT goes to the same Generator. The second goes to a fresh one, which tests the premise that both attempts share. After the third, you decide. |
| Agents that run at the same time damage shared files. | One worktree for each ticket, one Generator at a time in it, and one writer for each file of the record. |

## Evidence

| Finding | Source | What it changed here |
| --- | --- | --- |
| Models from different families failed together on 17.0% of the candidates. With independent errors it would be 3.0%. Settling their disagreements with tests accepted 8.5% of the wrong changes and 78.9% of the correct ones. Settling them with another model accepted 13.6% and 45.1%. | [Three Agents Are Not Three Verifiers](https://neurips.cc/virtual/2026/171491), abstract of a workshop poster | Another vendor's model is not enough. The verdict rests on commands, and a disputed failure is settled by running it. |
| A review by the same model and one by another model found 56.7% of the planted errors together. Two by the same model found 42.7%. One review by another model was not clearly better than a fresh one by the same model. | [When Does a Second Model Help?](https://arxiv.org/pdf/2610.01471), preprint by one author | The Orchestrator reads the diff as well, so two vendors look at every change. |
| Reviewers that also had to explain and to propose a fix rejected 16.0% of the correct programs, instead of 10.6%. | [What Do Explanations and Fixes Add to LLM Code Review?](https://arxiv.org/pdf/2611.39209), short functions only | The Verifier gives evidence and no fixes. |
| Developers rejected 56.3% of an AI reviewer's comments, in 10,191 pull requests. The main reasons were false positives, comments out of scope, and a missed intent. | [Is Agentic Code Review Helpful?](https://arxiv.org/abs/2607.03316) | `/pr-review` compares with the ticket, and two models have to confirm a comment. |
| In root cause analysis, models confuse the part that shows a symptom with the part that causes it. | [LLM reasoning failures in cloud root cause analysis](https://uwaterloo.ca/waterloo-intelligent-systems-engineering-lab/projects/llm-reasoning-failures-cloud-root-cause-analysis) | A diagnosis names both, rules out another explanation, and shows that the symptom comes and goes with the cause. |
| Context files for repositories didn't generally help agents to succeed, and raised the cost by over 20% on average. | [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) | `/setup` writes only what an agent can't find in the code. |

The Verifier starts with GPT-6.2 Sol, because [GitHub describes it](https://blog.github.com/changelog/2026-11-17-openais-gpt-6-2-astra-and-gpt-6-2-sol-now-available/) as the model for in-depth code review.

## What the runtime really does

Tested on 29 December 2026 on the Copilot runtime 1.0.129 with scripted models, and read in the source of VS Code 1.152. The real models and the Agents window itself were not part of the test, because they need a login.

- An agent that is linked in `~/.copilot/agents` is found. A skill in `~/.agents/skills` is found without a link.
- When no model in an agent file is available, the subagent **runs on the model of the session, and nobody is told**. A model that is named in the call is used, or the call fails. So the Orchestrator names the model in every call.
- `skills:` in an agent file loads the skill, also when the agent runs as a subagent. This is how the principles become part of the Orchestrator and the Generator.
- A subagent doesn't get the repository's `AGENTS.md`. So the Generator is told to read it.
- `tools:` in an agent file leaves out everything that it doesn't name. With a Jira server connected, the Generator, the Verifier, and the built-in `explore` had none of its tools, and a call to one failed. The built-in `general-purpose` agent had all of them, and its comment went through. So the Orchestrator doesn't start that one.
- The agent can't open a skill that has `disable-model-invocation`. All skills here have it, so that none of them starts by itself in another chat. The Orchestrator opens them by path.
- The Agents window can pass agents on under an ID that starts with `vscode-agent-`. The plain name then fails with an error.
- **New Worktree** in VS Code makes up the name of the branch. So sessions start on **Branch**, and the Orchestrator creates the worktree. VS Code uses the folder `<repository>.worktrees` itself, and so does this setup.

## How the baseline improves

There are three layers. This repository is generic and holds the pattern, the principles, and the contracts. `/setup` turns the contracts into files for one repository, in its main clone. The work happens in worktrees, which use those files.

What a real repository teaches has to come back to the first layer, and names from a company must not come with it. So `/setup dry-run` goes through all steps in a scratch folder and ends with a report. Each finding names the shared file, what it assumes, what is true there, and the change that would help. The Verifier searches the report for names from the repository, and reads it as an outsider.

A finding changes this repository only if it holds for a kind of repository, such as C++ with CMake or reviews with one commit. What holds for one repository belongs in its own `.agents/`.

The first report came from a sample with C++, CMake presets, a submodule, Sphinx, and Zuul. It changed these things:

- A format check that looks only at commits passed a broken file. So the Generator commits first and runs the gate after that.
- The code changed its behaviour, and the requirement in the documentation stayed as it was. Both gates passed. So the standing criteria now cover it.
- Git refused to remove a worktree with a submodule, and a worktree whose preparation had failed looked ready.
- The contributing guide asked for another branch name, and for one commit that is amended. `repo.md` now says both, and the ticket ID stays the name on your machine.

## Rules and locks

There are no hooks. So some rules are only instructions, and it is worth knowing which.

| Rule | What holds it |
| --- | --- |
| A subagent never writes to the tracker or to a pull request. | A lock: the three types in use have no such tool. A shell command could still do it, and there VS Code asks. |
| The Verifier runs on another vendor's model. | An instruction to name the model. Then a lock: that model is used, or the call fails. |
| Nothing leaves the machine before you accept it. | An instruction, and the question from VS Code. With **Allow all**, only the instruction is left. |
| The complete gate runs. | An instruction, and a last line that nobody can mistake for a pass. |
| The report of a dry run has no names from the project. | An instruction, a search that the Verifier runs, and you, because you read it before you share it. |
| Nothing merges that didn't pass. | Only your server can guarantee that, with branch protection or with Zuul's own gate. |

The principles and the autonomy rules are unchanged from their source. One rule narrows them, and it stands in the agent files: external actions wait for you.

## Toward automation

The parts that a script needs are there. Every workflow starts from one line. The gate and the verdict have fixed formats. `state.json` says where a ticket stands. A run has ended when its state is `sent`, or when `waiting_for` says what it needs from you.

1. **Now:** you start each ticket, and you accept what is sent.
2. **On a schedule:** an [automation](https://code.visualstudio.com/docs/agents/run/automations) in VS Code can start the orchestrator agent. Begin with work that changes nothing, such as the triage of new defects every morning, or a review of each open pull request. The result waits in the outbox.
3. **By events:** when a ticket that moves, a new comment, or a failed job should start the work, put a **Message bus** in front of the Orchestrator. The article recommends that pattern when events decide what happens next. The three agents stay as they are.

A good sign that a workflow is ready for the next step is that you keep accepting its outbox without a change.

## Worth adding next

These are not built. Each one needs something that only you have, or should earn its place first.

- **A replay set:** ten to twenty finished tickets with known results. Run them again after every change to an agent, a model, or a rule, and compare. Without it, nobody can tell whether a change to this setup made it better. Anthropic's [guide to agent evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) explains how.
- **Mutation testing** as a `full` gate, for the lines that a change touches. It finds tests that can't fail.
- **Decision records** in each repository, such as `docs/adr/`. `/why` can only find a reason that somebody wrote down.
- **A scan for secrets and vulnerable dependencies** as a `dev` gate, where `/setup` finds none.
