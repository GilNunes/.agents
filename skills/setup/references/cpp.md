# C++

Open this when the repository has C++ code. It adds to `commands.md` and `agents-md.md`.

## What to propose for the local CI

| Propose | List, and run only when asked for |
| --- | --- |
| The gcc build, in the container of CI | clang, or any second compiler. If CI builds only with clang, that one is the default |
| The unit tests of that build, with `ctest` | ASAN, TSAN, UBSAN, and MSAN |
| The documentation, such as Sphinx or Doxygen | clang-tidy, cppcheck, and other static analysis |
| `clang-format`, if CI checks it | Coverage, benchmarks, fuzzing |
| | Cross builds, and tests under an emulator |
| | The same build without the container |

Look for the build types in `CMakePresets.json`, the toolchain files, the options of the top `CMakeLists.txt`, the CI scripts, and the wrapper scripts for developers. Each sanitizer that exists there gets its own entry, with its own build folder, because two of them can't share one.

## Pick tests with ctest

- **`list`:** `ctest -N` prints the names. `ctest --show-only=json-v1` also gives the executable and the labels of each test.
- **`select`:** `-R '<regex>'` for names, or `-L '<label>'`. Always with `--no-tests=error`. A regex of many names can get too long for ctest. Then use the common start of the names, or a label.
- **`find`:** write down how it works in this repository. These usually help:
  - The CMake target of a test: `grep -rn "add_test\|gtest_discover_tests\|add_executable" --include=CMakeLists.txt <folder>`
  - The sources that include a header: `grep -rl '<header>' --include='*.cpp' --include='*.h' .`
  - With Ninja, what depends on a file, transitively: `ninja -C <build> -t query <object>` and `ninja -C <build> -t deps`
- **Name patterns** are worth a line: `gtest_discover_tests` calls them `<Suite>.<Case>`, and parameters add `/<n>`.

## What AGENTS.md has to say about C++ code

Look for these, and write down only what holds here and what no tool checks:

- The language standard, and features that are banned or preferred, such as exceptions, RTTI, or allocation after start-up
- Errors: exceptions, error codes, `std::optional`, or a result type of the project
- Ownership: which smart pointers, who frees, and how raw pointers are meant
- Threads: which thread calls what, which locks exist and in which order, and what may block
- Headers: the order of includes, forward declarations, and what is public
- The types of the project that replace the ones of the standard library
- How a new source file, test, or component gets into CMake, with an example to copy
- Generated code: from which file, by which command, and into which folder
- How logs are written, and with which level
