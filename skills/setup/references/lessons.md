# Lessons learned

What earlier setups got wrong or found missing, as rules for the gate script and `repo.md`. Each one cost a real run time or a wrong verdict. Apply them to every repository, unless the repository makes one impossible; then say so in `repo.md`.

## Gate levels

- **`affected` is the default level.** The Generator runs it locally, once for each commit that it hands over, and the Verifier doesn't repeat it. The full proof is CI on the draft pull request, which is opened as soon as the Verifier accepts. `dev` and `full` run only when the user asks for them. On one ticket, the full local `dev` gate cost 78 of 103 minutes for an 8-line change, while CI ran the same checks and more anyway.
- **The gate decides what is affected, not an agent.** An agent that picks tests by reading the code picks what it thinks matters. Let the build tool decide:
  1. Build as usual.
  2. Write a timestamp file, wait one second, and touch every compiled source and header that changed since the base. For a changed build file in a subdirectory, touch every source in that directory.
  3. Build again. The build tool relinks exactly the test executables that depend on the touched files. With Ninja, header dependencies count, because its deps log records every include.
  4. Run the tests whose executable is newer than the timestamp.
- **Be conservative where the build can't tell.** These run every slow test: a change to the top-level build files, to the build modules, to vendored code, or to any file that a test may read at run time, such as configuration or test resources. Docs, Markdown, scripts that no test runs, and CI files run no slow test.
- **A change of the documentation builds the documentation.** No test notices a broken page, so a gate that runs none for it proves nothing. `affected` runs the documentation build of CI, with the same command and with warnings as errors if CI has that, as soon as the change touches one of its sources: a page, a file that a page includes, a docstring or comment that it extracts, a diagram, or its configuration. That holds even if the build is only in `full` because it is slow. If the script can't tell, it builds. Without such a change, it prints `SKIP`. If the build can't run here, it prints `REMOTE`, and the reply says that nobody has built the documentation yet. Write into `repo.md` which paths count.
- **Run the fast tests in full.** Select only within the slow suite. Unit tests that take seconds don't need a selection.
- **Select CTest tests by number, not by name.** `ctest --show-only=json-v1` lists every test with its command and labels. A test's number is its index plus one. Pass the numbers as `-I 0,0,0,<n>,<n>,...`, written to a file if the list is long. Don't combine `-I` with `-L`, because with a label filter `-I` counts within the filtered set. A regex of test names can exceed CMake's regex size limit.
- **Prove the selection.** Once on a change that should select no slow test, and once with one test source touched, which should select exactly that executable's tests. Then prove the documentation: a change of one page builds it, and a broken reference in that page fails. Write the results into `repo.md`.

## Output of the gate

- **A run that isn't complete never says PASS.** A single gate, a skipped phase, or an affected subset ends with `PARTIAL`, which means that everything that ran has passed. Only the complete level prints `PASS`. A failure is always `FAIL`, also in a subset.
- **Print the commit and whether the tree is clean** on the last line, so that a result can't be applied to another commit.
- **Print each phase with its time and its test count,** such as `build 20s; unit 10s (1000 tests, exit 0); integration none of 500 affected; docs built 30s`. That table is how the user sees where the time goes.
- **A phase that runs no test fails.** A filter that matches nothing must not pass.
- **Stream test output while it runs,** for example `ctest ... | tee`, and print the exit code. When a container dies in the middle, the log still shows how far it got.

## Running the gate

- **Reuse build directories, and configure them fresh each run** (`cmake --fresh`). The build stays incremental, and nothing left in the cache from another run changes the flags.
- **Delete generated documentation output before and after each docs build,** so that nothing of an earlier run is read and the checkout is left clean.
- **Run containers as the calling user.** Some tests skip when they run as root, and files written as root break the next run.
- **Cross-compiled tests through an emulator are slow.** Measure each phase once on the untouched base, and write the times into `repo.md`. One serial suite under `qemu-aarch64` took 26 minutes.
- **Keep the list of excluded tests in the script,** one line per test with its exact name, the date, and the reason, and say the same in the known issues.
- **Replace the script with `mv`, and never edit it in place.** Bash reads a script while it runs, so an edit can break a gate that is running.

## CI

- **Find out how CI starts, and whether it runs on a draft.** Some projects start `check` only after a label or a comment such as `recheck`, after the PR is opened and after every push. Some skip drafts until a label is set. The Orchestrator does it without asking, so write down the exact label or comment. If no file in the repository says so, ask the user, and record who stated it and when.
- **Record how long CI takes.** Read the job times of a recent merged pull request with the CI tool, and write the longest job and the total into `repo.md` as the CI duration. The Orchestrator waits that long before its first check, and then checks every 15 minutes.
- **A CI result counts only for the PR's head commit.**

## repo.md

- **Say where each fact comes from:** a file and line, a command and what it printed, or the user and the date.
- **Name the default gate level, and what counts as a pass at each level,** as the exact last line and exit code.
