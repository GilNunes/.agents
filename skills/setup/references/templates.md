# Templates

These texts go out under the user's name: commit messages, pull requests, tickets, comments on a defect, recommendations, review comments, and replies to one. Each one follows a template, and `templates` in `commands.json` says where it is.

## Find what this repository asks for

Collect the rules for each text from all of these places, because one of them rarely has them all. When two disagree, the higher one in this list wins, and you tell the user:

1. **What a tool uses or enforces:** the pull request template of the host, the `commit.template` of Git, a linter for commit messages, or a CI job that reads them.
2. **What the documentation says:** the contributing guide, and all source pages of the documentation. In a Sphinx project, those are the files below the folder with `conf.py`, together with the files that they include. Search for "commit message", "pull request", "review", "defect", and "template".
3. **What people do:** the last 20 merged pull requests and closed defects, if nearly all of them have the same form.

If none of them says anything about a text, use the default from this page.

Then give the text its template:

- **A file that can be filled in as it is** stays where it is. `commands.json` points to it, because a copy goes out of date.
- **Rules become a file** in `templates/`, with every one of them in it: the order, the required fields, the lengths, and the wording that is prescribed. If a check exists, a text that is written from the template has to pass it.
- **A default becomes a file** in `templates/` too.
- **Several files for one text**, such as one for each kind of pull request, all stay, each with its kind as the key.

Where pull requests are merged by squash, their title and text become the commit message. So they follow the rules for commit messages as well.

Write the comment on a defect in the markup of the tracker. An existing comment shows which one that is.

These files belong to the user, who can change every word. A later `/setup` keeps their version, and only reports when the specification has changed since.

## Defaults

Angle brackets hold what to fill in. Leave out a line that has nothing to say.

### Commit message

```text
<ticket ID>: <what this commit does, as a command, in about 50 characters>

<Why it is needed, and why this way. Wrap at 72 characters. The diff
shows what changed, so describe only what a reader wouldn't see there.>
```

### Pull request

```markdown
<ticket ID>: <what is different for the users of this code>

## Why
<the problem in one or two sentences, with a link to the ticket>

## What changes
- <behaviour before and after, not a list of files>

## Verified
- <each command that passed on <commit>, with the number of tests>. Only CI can run: <commands>
- <the test or command that shows the new behaviour>

## Look here first
- <the riskiest file or decision, and why>
```

### Ticket

Leave out the part for the other kind.

```text
Title: <what is different afterwards, in about 60 characters>
Type: <story, task, or defect>

Why: <the problem, and who has it, in one or two sentences>

For a defect:
Happens: <what happens, with the exact error text>
Expected: <what should happen, and where that is specified>
Steps: <how to get there, and how often it happens>
Version: <version or commit, and the environment>
Log pattern: <the messages that identify it, with their time in the trace>

Acceptance criteria:
1. <a line that a test can fail>

Not part of it: <what somebody could expect, and doesn't get>
Starting points: <file and line, or component>
Assumptions: <what was assumed, to be confirmed>
Open questions: <what only a person can answer>
```

### Recommendation

The comment that ends a research ticket or a proof of concept on paper. Under 200 words, without the sources.

```text
Recommendation: <the option, and the reason that decided it>
Compared: <each option with its strongest point for and against>
Against it: <the strongest reason, and what would change the decision>
Open: <what is not settled, and the smallest proof of concept that settles it>
Sources: <links, only those that a statement above uses>
```

### Comment on a defect

Under 150 words.

```text
Result: <duplicate, fixed, not a defect, needs info, or new>, confidence <n>%
Root cause: <one or two sentences, with file and line>
Evidence: <the log pattern with its time in the trace, and the command that reproduces it>
Affected: <versions or variants, and since when>
Workaround: <what to do until it is fixed>
Severity: <proposal, with its reason>
Next step: <who does what>
```

### Review comment

One to three sentences, about the code and not its author.

```text
<The input or state that triggers it, and the wrong result.> <The line of the ticket, the interface, or the check that it breaks.> <For must fix: what has to hold instead.>
```

### Reply to a review comment

One to three sentences, the way a colleague talks. Take the line for the decision.

```text
fix:      Fixed in <commit>. <What changed.>
clarify:  <The answer.> <What is clearer now>, in <commit>.
disagree: <The evidence, with file and line or a command.> <What would change my mind.>
later:    Right, but <ticket ID> doesn't cover it. I propose a new ticket: <title>.
ask:      <One question that is quick to answer.>
```
