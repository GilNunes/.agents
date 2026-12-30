# AGENTS.md of the repository

The agents read two things about a repository: `commands.json`, and its `AGENTS.md`. `AGENTS.md` is what somebody has to know to write code here that a reviewer would accept. It is the only file with rules, for every agent and on every model, so nothing can contradict it.

## Which file

| In the root of the repository | What `/setup` does |
| --- | --- |
| No `AGENTS.md`, and no `CLAUDE.md` | Creates `AGENTS.md`, and nothing else |
| `AGENTS.md` | Adds what is missing to it, and corrects what is wrong. Then it creates a `CLAUDE.md` with the one line `@AGENTS.md`, if there is none, so that Claude reads the same rules everywhere |
| `CLAUDE.md` with rules of its own | Takes over into `AGENTS.md` what is relevant and still true. Then it proposes to leave only `@AGENTS.md` in `CLAUDE.md` |

- **`CLAUDE.md` never has a rule of its own.** Two files with rules drift apart, and then each model follows another one.
- **Keep the words of people.** Add to a section that exists, in its style. Don't rewrite or reorder what is right.
- **Other files with rules count too:** `.github/copilot-instructions.md`, `.cursorrules`, the contributing guide, and an `AGENTS.md` in a subfolder. Read them, and look for contradictions. Don't change them.

## When two things contradict each other

It can be two files, two places in one file, or a file and the code. Collect all of them first. Then ask the user once, with one row for each:

| # | One says | The other says | What the code and CI do | Proposal |
| --- | --- | --- | --- | --- |
| 1 | `AGENTS.md:14`: tests go beside the code | `CLAUDE.md:8`: tests go into `test/` | 212 of 230 tests are in `test/` | `test/` |

Write the answer into `AGENTS.md`, and correct the line that was wrong, also in `CLAUDE.md`. Never decide a contradiction by yourself, and never leave one in. If the user doesn't answer, leave both lines as they are, and say that this one is open.

## Before you change a file that people wrote

Show the complete change as a diff, and write it after the user's yes. That is one question, together with the contradictions. If Git tracks the file, the change stays uncommitted in the main clone, and the user decides how it gets to the others. If you created the file, add its path to `.git/info/exclude`, such as `/AGENTS.md`, and the worktree script links it into each worktree.

## What makes it good

In a study of such files, overviews of a repository didn't help agents to succeed, and the files raised the cost by over 20%. They are useful for the practices that somebody wouldn't expect. So:

- **Each line changes what an agent does.** If they would do it right without the line, leave it out. "Write clean code" and a list of all folders go.
- **Point to an example instead of describing it.** "A new handler looks like `src/users/get_user.cpp`" is worth more than ten rules.
- **Each rule has its reason or its source:** a file and line, a page, or "asked for in 6 of the last 30 reviews".
- **What a tool checks isn't in it.** The format check already says it.
- **150 lines at most.** Every agent pays for each of them on every task.

## Where to find it

1. **What reviewers ask for.** Read the review comments of the last 30 merged pull requests. What comes up three times is a rule that nobody wrote down. This is the best source.
2. **The contributing guide, the coding guidelines, and the configuration of the linters**, for what they switch off and why.
3. **The code that changed most in the last year**, for the patterns in use. Compare old and new code: when they differ, the new one is the example, and the old one is a trap.
4. **Good tests.** Look for two or three that a new one can be copied from, with the fakes and the helpers that they use.
5. **Commits that repaired something**, such as "fix build" or "revert", for the traps.

## The form

Leave out a section that has nothing to say.

```markdown
# <repository>

<One sentence: what this is, and for whom.>

## Write code

- New <kind of thing> goes into `<folder>`, and looks like `<file>`.
- <A convention that no tool checks, such as how errors are returned>, as in `<file:line>`.
- Never edit `<generated folder>`. Change `<source>`, and run `<command>`.
- Don't use <old pattern>, which is still in `<folder>`. Use <new pattern>, as in `<file>`.
- A new dependency needs <what>.
- Reviewers ask for <what>, in <n> of the last 30 pull requests.

## Write tests

- A test for `<folder>/<file>` is in `<folder>`, is called `<name>`, and looks like `<file>`.
- Use `<fake or helper>` for <what>. Don't mock <what>.
- A new test gets into the build with `<lines>` in `<file>`.
- <What can't be tested here, and what to do instead>

## Run it

- Run the product with `<command>`, use it with `<command>`, and stop it with `<command>`.

## Documentation

- <Which page or requirement changes with which code>

## Risk areas and traps

- `<path>`: <what a mistake costs here>
- <Where the code misleads>

## Deliver

- Base branch `<name>`. Ticket IDs `projdev-<number>`. Worktrees and local branches use exactly this spelling. On the server the branch is <the ticket ID, or the pattern with an example>.
- <One commit or several>. After a review: <new commits, or amend>. Update a branch by <merge or rebase>.
- A pull request also needs <changelog, labels, sign-off, approvals>.
- CI starts on a draft <by itself, with the label `<name>`, or with the comment `recheck`>, after it is opened and after each push. It has started when <what shows it>. It takes about <n> minutes.

## Before every commit

- Every new or changed behaviour has a test that fails when the change is taken out.
- No command, test, or check was removed, skipped, or loosened, unless the ticket says so.
- Every page and comment that the change makes wrong is corrected with it.
- The diff has no secret, no token, and no path from somebody's machine.
- <a rule from the contributing guide that no command checks>
```

Nothing about this machine or this user goes in, because the file can be committed one day. The tools and the paths of the templates are in `commands.json`.
