# commands.json

`<main>/.agents/commands.json` lists every command that builds, tests, or checks this repository. It also names the tools for the tracker and the code host, and the templates. It is data. It decides nothing, and no program reads it. The commands with `"default": true` are the **local CI**: the short part that the user wants to see pass on this machine. The Generator runs it before it hands over, and the Verifier runs it again on the commit. The full set runs on the real CI. The agents pick the tests themselves.

## The form

```json
{
  "commands": [
    {
      "name": "build-gcc",
      "what": "Builds everything with gcc in the container of CI",
      "kind": "build",
      "default": true,
      "applies": "a source, a header, or a CMake file changed",
      "run": "docker run --rm -u $(id -u):$(id -g) -v \"$PWD:$PWD\" -w \"$PWD\" registry/build:12 sh -c 'cmake --preset gcc && cmake --build --preset gcc'",
      "pass": "exit code 0",
      "minutes": 4,
      "needs": ["docker"],
      "ci": { "job": "build-gcc", "votes": true },
      "source": "ci/build.sh:14"
    },
    {
      "name": "test-gcc",
      "what": "Runs the unit tests of the gcc build",
      "kind": "test",
      "default": true,
      "after": "build-gcc",
      "applies": "a source, a header, a test, or a file that a test reads changed",
      "list": "ctest --preset gcc -N",
      "select": "ctest --preset gcc --output-on-failure --no-tests=error -R '<tests>'",
      "run": "ctest --preset gcc --output-on-failure --no-tests=error",
      "find": "The tests of src/<component>/ are called <component>_*. `grep -rl <header> --include=CMakeLists.txt --include='*_test.cpp' .` finds the ones that use a header.",
      "pass": "exit code 0, and the number of tests is not 0",
      "minutes": 9,
      "ci": { "job": "unit-tests", "votes": true },
      "source": "ci/test.sh:8"
    },
    {
      "name": "test-asan",
      "what": "Builds and runs the unit tests with the address sanitizer",
      "kind": "analysis",
      "default": false,
      "applies": "asked for",
      "run": "...",
      "pass": "exit code 0",
      "minutes": 35,
      "ci": { "job": "asan", "votes": true },
      "source": "ci/asan.sh:3"
    },
    {
      "name": "integration",
      "what": "Runs on the lab nodes",
      "kind": "test",
      "default": false,
      "run": null,
      "why_not_here": "needs the lab nodes",
      "ci": { "job": "integration", "votes": true },
      "source": "zuul.d/jobs.yaml:12"
    }
  ],
  "tools": {
    "tickets": { "where": "Jira", "read": "<tool>", "comment": "<tool>", "create": "<tool>" },
    "pull_requests": { "where": "GitHub", "read": "<tool>", "comment": "<tool>", "create": "<tool>" },
    "ci": { "where": "Zuul", "read": "<tool>" },
    "logs": { "format": "DLT", "read": "<tool>" }
  },
  "templates": {
    "commit": ".agents/templates/commit.md",
    "pull-request": ".github/pull_request_template.md",
    "ticket": ".agents/templates/ticket.md",
    "defect-comment": ".agents/templates/defect-comment.md",
    "recommendation": ".agents/templates/recommendation.md",
    "review-comment": ".agents/templates/review-comment.md",
    "review-reply": ".agents/templates/review-reply.md"
  }
}
```

| Field | What stands in it |
| --- | --- |
| `name` | Short and unique. The user types it, such as `with test-asan` |
| `what` | One sentence |
| `kind` | `build`, `test`, `docs`, `format`, `lint`, `analysis`, or `package` |
| `default` | `true` if it is part of the local CI. The user decides that |
| `applies` | Which change needs it, in words |
| `after` | The command that has to run first, if there is one |
| `run` | The complete call, for `bash` in the root of a worktree. `null` if it can't run here |
| `list` | Tests only: prints the names of all tests, and runs none |
| `select` | Tests only: the same as `run` for some tests, with `<tests>` where the filter goes |
| `find` | Tests only: how to get from a changed file to its tests here |
| `pass` | What has to be true for a pass |
| `minutes` | Measured once on the untouched base, or `null` |
| `needs` | What has to be installed or running |
| `ci` | The job in CI that does the same, and whether it votes. `null` if CI doesn't do it |
| `why_not_here` | Only with `"run": null` |
| `source` | The file and line that the call comes from |

Keep the calls complete. An agent copies a call and runs it, and doesn't put it together. Leave out a field that has nothing to say.

`tools` says how this machine reaches each source. One that isn't connected gets `"read": null`, and `missing` says what the user has to add. Never put a token in. `templates` has the path of each text from the root of the main clone. One text with several templates gets an object, with the kind as the key.

## The local CI

**The user specifies it.** Propose it, with the minutes of each command, and let them choose. They can change it at any time by turning `default` around in the file.

Propose a command when it votes in CI or the contributing guide asks for it, and it runs on an ordinary machine, without secrets, in minutes. One build is enough: take the compiler and the container that CI uses for its main build. So the usual proposal is one build, its tests, the documentation, and a format check that takes seconds.

These are listed and not proposed: sanitizers, static analysis, coverage, other compilers, other platforms, packaging, performance, and a way without the container if CI has one. The user asks for them by name, such as `with test-asan`, or with `full`. When a stack has a file of its own in this folder, such as `cpp.md`, it says more.

It runs at least twice for each change, so say what it takes in total. If that is more than 15 minutes, propose which command to leave to the real CI.

## 1. List everything that exists

| System | Where | Doesn't vote when |
| --- | --- | --- |
| Zuul | `zuul.yaml`, `zuul.d/`, `.zuul.yaml`, `.zuul.d/` | `voting: false` |
| GitHub Actions | `.github/workflows/`, with `pull_request` or `merge_group` | It isn't among the required checks. `gh api repos/<owner>/<repo>/rules/branches/<base>` lists those. |
| GitLab CI | `.gitlab-ci.yml` and every file in its `include` | `allow_failure: true` |
| Jenkins and others | `Jenkinsfile`, `azure-pipelines.yml`, `.circleci/config.yml`, `.buildkite/` | It depends on the server |
| Local tools | `.pre-commit-config.yaml`, `tox.ini`, `noxfile.py`, `Makefile`, `package.json`, `CMakePresets.json`, scripts and containers for developers | The contributing guide doesn't name it |

Never list a job that publishes, deploys, or tags. In Zuul those are often in the pipelines `post`, `promote`, `release`, and `tag`.

## 2. Read a Zuul project

1. **Find the configuration.** Zuul reads the first one that exists of `zuul.yaml`, `zuul.d/`, `.zuul.yaml`, and `.zuul.d/`. It reads a folder with all its subfolders, in sorted order.
2. **Find the project.** Look at every `project` item that is for this repository. One without a `name` is for the repository that it is in. Take the jobs of its `check` and `gate` sections, and join both lists.
3. **Add the templates.** Each name in `templates` is a `project-template` with its own `check` and `gate` sections. Their jobs are added.
4. **Look outside.** A central repository can attach more jobs to this project, and templates and parent jobs are often defined there. The Zuul server knows the result. Ask the user for its address and tenant, and read these two:

   ```text
   <zuul>/api/tenant/<tenant>/pipeline/<check or gate>/project/<project>/branch/<base>/freeze-jobs
   <zuul>/api/tenant/<tenant>/pipeline/<check or gate>/project/<project>/branch/<base>/freeze-job/<job>
   ```

   The first lists every job. The second gives one job after inheritance, with its playbooks, variables, and nodes. If the server wants a login, ask the user for a clone of the central repository instead, and resolve the jobs in its files. Without either, keep the job in the list with `"run": null`, and the reason "defined in another repository". If you can't even see the jobs of a template, list the template.
5. **Resolve each job.** It takes what it doesn't set from its `parent`. Its own `run` playbook replaces the one of the parent. The `pre-run` playbooks add up, parent first, and show how to prepare a machine.
6. **Read the command from the tasks in the playbook**, such as `tox -e py312`. A job's name is not evidence of what it runs.
7. **Note the conditions.** `files` and `irrelevant-files` say which change needs the job. That goes into `applies`.
8. **Decide where it can run.** Special nodes in `nodeset`, `secrets`, or other repositories in `required-projects` usually mean `"run": null`.

## 3. Turn a job into a call

- **Call what CI calls:** the same script, the same container, the same versions. Another major version of a formatter formats differently. If this repository has its own way for a developer's machine, that one is the default, and the way of CI is listed too.
- **It has to be able to fail.** `tool | tee log` returns 0 whatever the tool found, unless the shell sets `pipefail`, and some tools report findings and return 0. Put into `pass` what has to be read then.
- **It never passes on old work.** An incremental build is fine if it notices every change. Some caches don't. Sphinx misses a reference that broke in a page that didn't change itself, unless it gets `-E`. A report file of the last run looks like a pass, so the call deletes it first.
- **A test run that collects nothing fails**, such as with `--no-tests=error`.
- **It only checks.** Use the mode of a formatter that reports and doesn't change a file.
- **It works in a worktree, and in two at once.** The `.git` of a worktree only points to the main clone. So a container needs the folder that `git rev-parse --git-common-dir` prints as well, mounted at the same path. Ports and names of containers must not clash.
- **It runs a container as the calling user.** Some tests skip when they run as root, and files that belong to root break the next run.
- **It needs no login inside a container.** What has to be fetched from a server is fetched before.
- **If the untouched base has findings already**, say in `pass` how many there are. More than that is a failure. A test that fails on the untouched base is excluded in the call by its exact name, and `what` says why and since when.

## 4. How CI starts and how long it takes

This goes into `AGENTS.md`, in the section "Deliver", because it holds for everybody.

- **How it starts on a draft, and whether it does.** Some projects start only after a label or a comment such as `recheck`, after the pull request is opened and after every push. Some skip drafts until a label is set. The Orchestrator does it without asking, so write down the exact label or comment. If no file says so, look at the last merged pull requests, and then ask the user.
- **How long it takes.** Read the job times of a recent merged pull request.

## 5. Check the list

- The file is valid JSON: `python3 -m json.tool` or `jq .` reads it.
- It has an entry for every job that CI runs on a change, and for every local tool that the contributing guide names. Count both. The checks on the last merged pull request show which jobs really ran.
- Each default ran once on the untouched base in a fresh worktree, and passed. `minutes` comes from that run.
- Each default has been seen to fail. Break one thing, watch it go red, and undo it.
- `list` prints names, and `select` with one of them runs that test and no other.
