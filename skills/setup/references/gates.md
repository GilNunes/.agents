# Find the gates

A gate is a check that a change has to pass. There are two levels:

- **`dev`** is the core: what a contributor must pass before a pull request. It is the default.
- **`full`** is everything you can identify. It runs only when the user asks for it.

If you aren't sure about a gate, put it in `full` and tell the user.

| In `dev` | Only in `full` |
| --- | --- |
| It votes, or the contributing guide asks for it. And it runs on an ordinary machine, without secrets, in minutes. Usually that is format, lint, types, build, unit tests, and documentation. | Everything else, such as integration, other platforms, other repositories, packaging, performance, and what doesn't vote |

## 1. List everything that exists

| System | Where | Doesn't vote when |
| --- | --- | --- |
| Zuul | `zuul.yaml`, `zuul.d/`, `.zuul.yaml`, `.zuul.d/` | `voting: false` |
| GitHub Actions | `.github/workflows/`, with `pull_request` or `merge_group` | It isn't among the required checks. `gh api repos/<owner>/<repo>/rules/branches/<base>` lists those. |
| GitLab CI | `.gitlab-ci.yml` and every file in its `include` | `allow_failure: true` |
| Jenkins and others | `Jenkinsfile`, `azure-pipelines.yml`, `.circleci/config.yml`, `.buildkite/` | It depends on the server |
| Local tools | `.pre-commit-config.yaml`, `tox.ini`, `noxfile.py`, `Makefile`, `package.json`, `CMakePresets.json` | The contributing guide doesn't name it |

Never run a job that publishes, deploys, or tags. In Zuul those are often in the pipelines `post`, `promote`, `release`, and `tag`.

## 2. Read a Zuul project

1. **Find the configuration.** Zuul reads the first one that exists of `zuul.yaml`, `zuul.d/`, `.zuul.yaml`, and `.zuul.d/`. It reads a folder with all its subfolders, in sorted order.
2. **Find the project.** Look at every `project` item that is for this repository. One without a `name` is for the repository that it is in. Take the jobs of its `check` and `gate` sections, and join both lists.
3. **Add the templates.** Each name in `templates` is a `project-template` with its own `check` and `gate` sections. Their jobs are added.
4. **Look outside.** A central repository can attach more jobs to this project, and templates and parent jobs are often defined there. The Zuul server knows the result. Ask the user for its address and tenant, and read these two:

   ```text
   <zuul>/api/tenant/<tenant>/pipeline/<check or gate>/project/<project>/branch/<base>/freeze-jobs
   <zuul>/api/tenant/<tenant>/pipeline/<check or gate>/project/<project>/branch/<base>/freeze-job/<job>
   ```

   The first lists every job. The second gives one job after inheritance, with its playbooks, variables, and nodes. Without access, keep the job in the list as `REMOTE`, with the reason "defined in another repository". If you can't even see the jobs of a template, list the template.
5. **Resolve each job.** It takes what it doesn't set from its `parent`. Its own `run` playbook replaces the one of the parent. The `pre-run` playbooks add up, parent first, and show how to prepare a machine.
6. **Read the command from the tasks in the playbook**, such as `tox -e py312`. A job's name is not evidence of what it runs.
7. **Note the conditions.** `files` runs a job only when one of them changed. `irrelevant-files` skips it when nothing else changed. In `full`, do the same and print `SKIP`. In `dev`, run it always.
8. **Decide where it can run.** Special nodes in `nodeset`, `secrets`, or other repositories in `required-projects` usually make it `REMOTE`.

## 3. Turn a job into a command

- Call what CI calls. If the job runs a script, a container, or a tox environment, run the same one. A local copy of its steps drifts.
- Use the same versions as CI. Another major version of a formatter formats differently.
- If a job can't run here, keep it as `REMOTE` with the reason. Never leave a job out without saying so.

## 4. Check the list

Count the different jobs that CI runs on a change, with one for each template that you can't see into. Add the local tools that the contributing guide names. The list of gates in `repo.md` has exactly that many rows.
