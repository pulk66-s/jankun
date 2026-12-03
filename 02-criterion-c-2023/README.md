# criterion-c — a small re-implementation of Criterion

A unit-test framework for C written in January–February 2023, re-implementing the
core ideas of [Criterion](https://github.com/Snaipe/Criterion) from scratch: the same
`Test(suite, name)` / `cr_assert_*` style, plus a launcher that finds, builds and runs
your tests and reports coverage with `gcov`.

## Features

- **Test registration without a list** — `Test(suite, name) { ... }` expands to a
  function plus a `__attribute__((constructor))` that registers it before `main` runs
  ([`src/lib/tests/macros.h`](src/lib/tests/macros.h)).
- **Assertions** ([`src/lib/asserts`](src/lib/asserts)):
  `cr_assert`, `cr_assert_eq`, `cr_assert_neq`, `cr_assert_lt`, `cr_assert_gt`,
  `cr_assert_lte`, `cr_assert_gte`, `cr_assert_str_eq`, `cr_assert_str_neq`.
  A test fails if any of its assertions fails; execution continues to the end of the test.
- **Output capture** — stdout and stderr are redirected into a 4 KiB buffer during each
  test, so `assert_stdout("...")` and `assert_stderr("...")` check what the code printed.
- **Memory-leak checks** — a `malloc` / `free` wrapper ([`src/lib/memory`](src/lib/memory))
  records every allocation with file, line and function. `MemoryTest(suite, name, call)`
  runs `call` and prints the leaks found; `MemoryTestLeakAllowed(..., n)` tolerates `n` of them.
- **Test discovery** — the `criterion` launcher walks the test folder recursively, collects
  every `.c` file, writes a Makefile in `tmp/` that compiles them with the framework's
  runtime and `--coverage`, builds and runs the result.
- **Report** — `Passed: X, Failed: Y, Total: Z`, the list of failing `suite.name`, then a
  `gcov` run on the test files and a list of files that were not executed.
- **CI** — [`.github/workflows/push.yml`](.github/workflows/push.yml) builds and runs the
  launcher on every push / PR, and on the `release` branch publishes a GitHub release with
  the binary and a zip of the sources.

## Build and run

Requires `gcc`, `make` and `gcov`.

```bash
make                                         # builds ./criterion
./criterion --help
./criterion                                  # tests in ./tests/ (default)
./criterion -f tests_scenario/folder_recursion
./criterion -f tests_scenario/basic_libc -mf "-I./tests_scenario/basic_libc"
```

| Flag | Meaning |
|---|---|
| `-h`, `--help` | print usage |
| `-f`, `--folder <dir>` | folder containing the test files (default `./tests/`) |
| `-mf`, `--makefile-flags "<flags>"` | extra `CFLAGS` written into the generated Makefile |

The launcher must be run from this folder: the generated Makefile references the
framework sources under `src/` and writes to `tmp/`.

## Example

From [`tests_scenario/basic_libc/tests/strcmp.c`](tests_scenario/basic_libc/tests/strcmp.c):

```c
#include "criterion.h"
#include "libc.h"

Test(strcmp, basic_compare)
{
    cr_assert_eq(my_strcmp("Hello", "Hello"), 0);
}
```

From [`tests_scenario/folder_recursion/test1.c`](tests_scenario/folder_recursion/test1.c),
which deliberately mixes passing and failing tests:

```c
Test(output, stdout)
{
    printf("Hello");
    assert_stdout("Hello");
}

void memory_leak_func_2()
{
    __attribute__((unused))char *ptr = malloc(sizeof(char) * 10);
}

MemoryTest(basic, memory_leak2, memory_leak_func_2());
MemoryTestLeakAllowed(basic, memory_leak3, memory_leak_func_2(), 1);
```

Running `./criterion -f tests_scenario/folder_recursion` prints, among the compiler and
`gcov` output:

```
Memory leak of 10 blocks at 0x... allocated by the function memory_leak_func_2 in tests_scenario/folder_recursion/test1.c:67
Passed: 5, Failed: 4, Total: 9
Test multiple.basic1 is not passed
Test output.stderr2 is not passed
Test string.test2 is not passed
Test basic_test.test2 is not passed
```

## Layout

```
src/
├── main.c, args/, config/   # the `criterion` launcher: flags, test folder, makefile flags
├── launcher/                # recursive .c discovery, Makefile generation, build, gcov
├── lib/                     # runtime linked into the test binary
│   ├── tests/               # Test / MemoryTest macros, registry, run loop
│   ├── asserts/             # cr_assert_*, stdout/stderr capture
│   ├── memory/              # malloc/free tracking for leak detection
│   └── launch/main.c        # main() of the generated test binary + summary
└── types/                   # linked lists for tests, files and allocations
tests/                       # default test folder
tests_scenario/              # sample projects: basic_libc, folder_recursion
```

## Limitations

Unlike the real Criterion, all tests run **in the same process**, sequentially: there is
no fork per test, so a crash, an infinite loop or an `exit()` in tested code stops the
whole run, and there are no timeouts, fixtures (`.init` / `.fini`) or parameterised tests.
Leak tracking only sees allocations made through the wrapped `malloc` macro.
