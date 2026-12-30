# The report of a dry run

The reader of this report improves the shared agents. They have never seen this repository, and they must not find out whose it is. They need to know what kind of repository it is, where the shared files didn't fit, and what to change.

A finding is one of these two:

- Something in the shared files that made you fail, guess, or take a detour here
- Something in this repository that an agent would trip over later, such as documentation that no command checks

A weakness of the project that makes no difference to an agent is not a finding.

## Look at every area

For each area, ask what the shared files assume, and whether it is true here. Give each one a result: `fits`, `gap`, `doesn't apply`, or `not checked`.

| Area | What to find out |
| --- | --- |
| Structure | One project or many? How do the parts depend on each other? Are there submodules, other repositories, vendored code, generated code, or large files? How big is a checkout? |
| Build, such as C++ with CMake | What starts a build: presets, a wrapper script, a container? Which compilers and targets, and is anything cross-compiled? Where do packages come from? What does the first build in a fresh worktree cost? Can one part be built alone? Which checks look at all files, and which only at the change? |
| Tests | Which levels are there? How do you run a single test? What needs hardware, a simulator, a licence, or a network? What is flaky or switched off? Does a run without tests fail? |
| Documentation, such as Sphinx | Is it in one folder, beside the code, or in comments? What builds it, and are warnings errors? What do its extensions need? Does it hold requirements or links that a change has to keep up to date? What notices that a code change made a page wrong? Does a default command build it when only a page changes? |
| Contribution | How does a review work: pull requests, merge requests, or changes whose one commit is amended? Which rules are there for branch names, commits, sign-off, release notes, owners, and size? Can a change span repositories? Are there release branches? Where do the contributing guide, the template, and CI contradict each other, or the shared files? |
| Templates | Where does it specify the commit message, the pull request, the comment on a defect, and the reply to a review comment: a check, a page, only habit, or nowhere? Which rule has no place in a template? |
| Commands | How many jobs did you find, and how many could you resolve? Which can't run here, and why? Which command can't fail, whatever it finds? Which ones became a default, how long do they take, and are they what people here really run before a review? How does an agent get from a changed file to its tests? |
| Rules | Which files with rules were there, such as `AGENTS.md` and `CLAUDE.md`? What do they leave out, and where do they contradict each other or the code? What do reviewers ask for again and again? Which conventions does no tool check? |
| Worktrees | What doesn't work in a worktree, or in two at once: tools, caches, ports, paths, disk space? What is missing in a fresh one? |
| Sources | Which of the tracker, the pull requests, the CI results, and the logs could you read, and with what? What does a defect report contain that no tool here can open? What would a log pattern need in order to find the same defect again? |
| Other agent files | Which ones exist, and where do they contradict the shared files? |
| Runtime | Which model, tool, or subagent was refused or missing? What did the user have to approve, and how often? How long did the run take? |
| Shared files | Which instruction was missing, wrong, unclear, contradictory, or impossible? |

Then walk through the workflows on finished work. Only read, and start no loop. Take the last merged change of a feature ticket, the last closed defect, and the last pull request that had review comments. At each step of `/workflow-feature`, `/workflow-defect`, `/pr-reply`, and `/pr-review`, ask whether it would have worked here.

## Leave out what identifies the project

| Leave out | Write instead |
| --- | --- |
| Names of products, repositories, components, teams, people, customers, branches, jobs, and internal tools or packages | A placeholder that says what it is: `<component A>`, `<job 3>`, `<internal package manager>` |
| Ticket IDs, pull request numbers, and commit hashes of this repository | "a ticket ID of four letters and a number" |
| Addresses, host names, container images, and file shares | "the CI server", "an internal registry" |
| Code, log lines, error texts, commit messages, and comments | The rule or the pattern, in your own words |
| Paths | The same path with placeholders: `<component A>/test/`. Names that a public tool prescribes can stay, such as `CMakeLists.txt`, `conf.py`, and `zuul.d/`. |
| What the product does, and in which industry | Only what a finding needs, such as "software for a device" |
| Exact counts | Rounded ones: "about 40 components", "2,000 files" |

Names of public tools, languages, and standards can stay, with their versions. They are what makes a finding useful. Use the same placeholder for the same thing everywhere, and keep the list of what they stand for with your notes.

This finds words of the report that are also names in the repository. Put the text of the report into a temporary file first:

```bash
words() { sed -E 's/([a-z0-9])([A-Z])/\1 \2/g' | tr -cs '[:alnum:]' '\n' | tr '[:upper:]' '[:lower:]' | awk 'length > 2' | sort -u; }
{ git remote -v; git ls-files; git for-each-ref --format='%(refname)'; git log --format='%an %ae'; cat .gitmodules <the files that define jobs, targets, packages and owners>; } | words > <scratch>/names
words < <that file> | comm -12 - <scratch>/names
grep -nE '[A-Z][A-Z0-9]+-[0-9]+|#[0-9]+|[0-9a-f]{7,40}|://|@' <that file>
```

Most hits are ordinary words or public names, such as `build` or `cmake`. Every other one is a leak.

## Format

Findings come first by weight, and then by area. One finding is one problem. Write enough that the reader can change the shared files without asking, and nothing twice.

```markdown
# Setup report

- Shared files: commit <short hash of ~/.agents>, <date>
- Runtime: VS Code <version>, models <the ones that ran>
- Run: <duration>, <what the time limit cut off>

## Profile

<At most ten lines: size, languages with their share, build, tests, documentation, CI, how a contribution works, tracker. Then the layout as a small tree with placeholders.>

## What happened

| Step | Result | Reason |
| --- | --- | --- |
| Look | <n jobs found, m resolved> | |
| Default commands | <PASS, FAIL or not possible, with the time of each, and which ones were stopped> | |
| Other commands | <not run. How many can run here, and how many only CI can run, by reason> | |
| Worktree | <PASS, FAIL or not possible, and the time to prepare one> | |
| Templates | <how many of them this repository specifies, and where> | |
| Each default can fail | <n of m tried, and the ones that can't by their command> | |
| Picking tests | <whether `select` ran the chosen tests and no other, and how `find` works here> | |
| Workflows on paper | <which of them would have worked> | |

## Findings

### 1. <the problem in one line, for a reader who doesn't know the repository>

- Area: <from the table above>
- Weight: <`blocks`, `wrong`, `slow` or `idea`>
- Shared file: <file and section, or `missing`>
- It assumes: <what the shared file takes for granted>
- Here: <what is true, with numbers where they matter>
- Seen by: <the kind of command, count or time that showed it, and the number of the note>
- Done instead: <the detour in this run>
- Proposed change: <the rule or the text that would have helped>
- Holds for: <the kind of repository, such as "C++ with CMake presets", or `only this one`>

## Areas

| Area | Result | In a few words |
| --- | --- | --- |

## What fits

<The parts of the shared files that worked as they are, so that nobody breaks them.>

## Open questions

<What you had to guess, and what only the user can answer.>
```

This finding has the right level of detail. The reader knows what to change, and it names nobody:

```markdown
### 1. A check that looks only at commits passes a broken file

- Area: Commands
- Weight: `wrong`
- Shared file: `agents/generator.agent.md`, "3. Validate what you changed"
- It assumes: a check sees the files as they are in the checkout.
- Here: the format check compares the branch with its base, so it sees only what is committed.
- Seen by: breaking the format of a file. The check passed. After a commit it failed. Note 1
- Done instead: committed the break on the trial worktree, without a branch
- Proposed change: commit first, and then run the command.
- Holds for: every repository whose checks look only at the change, which is common for C++
```

`blocks` means that the setup or a workflow can't work in this kind of repository. `wrong` means that it works and misleads. `slow` means a detour, a guess, or a long wait. `idea` means that it works and could be better.

## Criteria for the Verifier

Read the report first, before the notes and before the repository, and as an outsider.

- An outsider can't tell from it whose repository this is, what the product does, or what a component, a person, or a team is called.
- Every hit of the two searches above is an ordinary word or a public name. The hash of the shared files is allowed.
- Every finding has a note with evidence. Repeat it where that takes under a minute, and see the same.
- Every finding names the file and section of the shared files that it is about, or says `missing`. The proposed change says what to write there.
- Every area has a result. `not checked` has a reason.
- Every note is in the report, or it isn't a finding.
