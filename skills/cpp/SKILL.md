---
name: cpp
description: Write or review C++. Ownership, bounds, interfaces, copies, threads, and the checks that show an error early.
---

# C++

`AGENTS.md` and the code around you win over this page. So does the standard that the project compiles with: look for `-std=` in `compile_commands.json`. Use nothing newer, and no C++26 feature unless the project uses it already.

## Look before you write

- **Search for what exists.** Look in the project's own library first, and then in the standard one. A loop written by hand where both have a function is the wrong answer.
- **Who uses it:** `grep -rn` for the name. For a header, also the files that get it through another one: `ninja -C <build> -t deps | awk '/#deps/{o=$1} /<header>/{print o}'`, in a folder that has been built.

## See errors early

- After each file, run `check` from `AGENTS.md`. Without one, `ninja -C <build> <full path>.cpp^` compiles exactly that file, and only with its full path. Without Ninja, take its call from `compile_commands.json` and add `-fsyntax-only`.
- For a header, compile a source file that includes it.
- Fix the first error first, because the rest often follow from it. A missing include is the most frequent one.
- **Silence is not a fix.** A cast, a `NOLINT`, a `#pragma`, a `const_cast`, or a `shared_ptr` that only makes the message go away hides the problem. Find out what the compiler is right about.

## Write

- **Ownership:** a type that owns something frees it in its destructor. Use `unique_ptr` unless the ownership is really shared. A raw pointer or a reference only looks.
- **Lifetime:** `string_view`, `span`, and references are for parameters. As a member or a return value, something has to outlive them, so say what. Growing a container invalidates its iterators and references. A lambda that outlives its scope captures by value, and a coroutine takes its parameters by value.
- **Bounds and numbers:** check an index, a size, or a count from outside before you use it. Mind `size() - 1` on an empty container, signed against unsigned, a narrowing conversion, and an overflow before an allocation.
- **Interfaces:** include what you use, and nothing else. Definitions go into the source file, unless they are templates or inline on purpose. Keep helpers out of the header. A change to a public type can break others who aren't rebuilt.
- **Copies:** take what you only read as `const&`, and what you keep by value with `std::move`. Use `const auto&` in loops. Look up a map once, with `find` or `try_emplace`.
- **Errors:** do it the way this project does. An exception never leaves a destructor, a `noexcept` function, a thread, or a C callback.
- **Threads:** know which thread calls you. Use one lock for one set of data, don't call foreign code while you hold it, and use `scoped_lock` for two. `const` doesn't mean safe to share.

## Test

- Build only the target that you need, and run only its tests. `ctest` needs `--no-tests=error`, because it passes when the filter matches nothing.
- **Sanitizers:** if `Commands` has one for this kind of change, run the affected tests with it. Otherwise leave it to the quality gates, and say in your answer which one matters here: address and undefined behaviour for memory and numbers, thread for concurrency.
- Claim that something is faster only with a measurement of a release build.

## Review

Look here first, because C++ from models has more of it than C++ from people:

- includes that nothing needs, and definitions in a header
- copies, missing moves, double lookups, and loops where the library has a function
- narrowing conversions, and deprecated functions

These are mostly a `note`. A `must fix` is a dangling reference, an access out of bounds, a race, undefined behaviour, or a broken interface, with the path that leads to it. Leave out what the compiler, `clang-tidy`, or the format check reports in the gates anyway.
