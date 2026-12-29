# Templates

Four texts go out under the user's name: commit messages, pull requests, comments on a defect, and replies to a review comment. Each one follows a template, and `repo.md` says where it is.

## Find what this repository asks for

Collect the rules for each text from all of these places, because one of them rarely has them all. When two disagree, the higher one in this list wins, and you tell the user:

1. **What a tool uses or enforces:** the pull request template of the host, the `commit.template` of Git, a linter for commit messages, or a CI job that reads them.
2. **What the documentation says:** the contributing guide, and all source pages of the documentation. In a Sphinx project, those are the files below the folder with `conf.py`, together with the files that they include. Search for "commit message", "pull request", "review", "defect", and "template".
3. **What people do:** the last 20 merged pull requests and closed defects, if nearly all of them have the same form.

If none of them says anything about a text, use the default from this page.

Then give the text its template:

- **A file that can be filled in as it is** stays where it is. `repo.md` points to it, because a copy goes out of date.
- **Rules become a file** in `templates/`, with every one of them in it: the order, the required fields, the lengths, and the wording that is prescribed. If a check exists, a text that is written from the template has to pass it.
- **A default becomes a file** in `templates/` too.
- **Several files for one text**, such as one for each kind of pull request, all stay. `repo.md` says when each of them applies.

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
- Gate `<level>` passed on <commit>. Only CI can run: <gates>
- <the test or command that shows the new behaviour>

## Look here first
- <the riskiest file or decision, and why>
```

### Comment on a defect

Under 150 words.

```text
Result: <known, duplicate, fixed, not a defect, needs info, or new>, confidence <n>%
Root cause: <one or two sentences, with file and line>
Evidence: <the log pattern with its time in the trace, and the command that reproduces it>
Affected: <versions or variants, and since when>
Workaround: <what to do until it is fixed>
Severity: <proposal, with its reason>
Next step: <who does what>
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
