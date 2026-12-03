# jankun — testing tools and automated grading, 2022 → 2026

Four small projects by **Hugo Marrassé**, gathered in one repository because they
share a theme I keep coming back to: **how do you check, automatically and fairly,
that a program does what it is supposed to do?**

It started in 2022 as a student side project (a Jenkins-based platform that ran
reference tests on classmates' C exercises), went through two attempts at writing
my own unit-test frameworks in C and C++, and came back in 2026 as a Rust
manifest-driven tester for shell projects. I now work as pedagogical staff at a
coding school, where automated grading is part of everyday work — so this
repository is also a record of where that interest came from.

None of these are polished products: they are learning projects, kept here with
their full commit history, warts included.

## Timeline

| Folder | Period | Language | What | Highlights | Commits |
|---|---|---|---|---|---|
| [`01-jankun-platform-2022`](01-jankun-platform-2022/) | Oct–Nov 2022 | Python, JavaScript, Jenkins XML | **myJankun** — a small CI/grading platform: a Discord bot, a Flask API and Jenkins jobs | Students submit a `.zip` from Discord; the API sends it to a parametrised Jenkins job that builds it with `make`, runs an input/expected-output test list and calls back the API, which e-mails the report. Tests are validated against a reference binary before being accepted. MariaDB + Docker Compose. | 65 |
| [`02-criterion-c-2023`](02-criterion-c-2023/) | Jan–Feb 2023 | C | A re-implementation of the core of the [Criterion](https://github.com/Snaipe/Criterion) unit-test framework | `Test(suite, name)` registration through `__attribute__((constructor))`, integer/string asserts, stdout/stderr capture, a `malloc` wrapper for leak detection (`MemoryTest`), recursive discovery of test files, a generated Makefile, `gcov` coverage report, GitHub Actions CI + releases. | 35 |
| [`03-cpptester-2023`](03-cpptester-2023/) | Jul–Sep 2023 | C++17 | **CppTester** — a Mocha/Chai-flavoured C++ test runner | Fluent `expect(x).to.be.equal(y)` API, `Test` / `TestBinary` macros, byte-level assertions on binary files (`expectBin(bin).memory(510).to.be.equal(0x55)`), compiles the test files itself with `g++`, exit code = number of failed tests, install script. | 18 |
| [`04-jankun-rs-2026`](04-jankun-rs-2026/) | Mar 2026 | Rust | **jankun** (Rust) — a black-box tester driven by JSON manifests | Tests grouped by "skills"; each test feeds `stdin` to a shell binary and checks the exit status and stdout/stderr against regexes in which `$VAR` and `$(cmd)` are expanded first; setup/clean hooks; a human-readable trace file. Ships two manifests (47 and 71 tests) for a minimal Unix shell project. | 3 |

Commit counts are the commits touching each folder (`git log --oneline -- <folder>`).

## What I learned

- **Isolation is the hard part of a test runner.** The 2023 C and C++ frameworks run
  every test in the same process: one segfault or `exit()` in the code under test
  stops the whole run, and a failing assertion in C only flips a flag. The 2026 Rust
  tool goes the other way and treats the program as a black box in a child process,
  which makes crashes (e.g. an expected status `139` for a segfault) just another
  result to check.
- **Output comparison needs to be flexible but explicit.** The 2022 grader compared
  stdout byte for byte; the 2026 one uses regexes with environment-variable and
  command expansion, so an expected output can say "whatever `pwd` prints here".
- **A grading pipeline is mostly plumbing.** In myJankun most of the code is not
  testing at all: it is moving zips between Discord, an API, Jenkins and e-mail,
  and keeping a database in sync. Validating each new test against a reference
  binary before accepting it was the one piece of pedagogy in the pipeline.
- **Compile-time registration tricks.** Both the C and C++ frameworks discover tests
  with GCC constructor attributes, the same idea Criterion uses, and generate the
  build of the test binary themselves (a Makefile in C, a `g++` command line in C++).
- **Configuration and secrets.** The 2022 code mixed `.env` files with credentials
  hard-coded in source; they have been removed from this repository's history and
  replaced with placeholders. Today I would put every secret in the environment from
  day one, use parameterised SQL instead of string-built queries, and add tests to the
  test tools themselves.

## Layout

```
.
├── 01-jankun-platform-2022/   # myJankun: discordBot/ (Node.js), webApi/ (Flask), jankun/ (Jenkins jobs + grader)
├── 02-criterion-c-2023/       # C unit-test framework (Criterion-like) + sample test scenarios
├── 03-cpptester-2023/         # C++ test runner, headers in includes/, runtime in src/Tests/, docs in doc/
└── 04-jankun-rs-2026/         # Rust manifest-driven tester + minishell manifests in tests/
```

Each folder has its own README with build/run instructions.

## History

Each folder used to be a separate repository. They were imported here with their
**full commit history preserved** (one merge commit per import), so `git log -- <folder>`
shows the original commits and dates. Credentials that had been committed at the time
were scrubbed from the whole history and replaced by placeholders such as
`<JENKINS_TOKEN>`, `<BREVO_API_KEY>` or `<DISCORD_BOT_TOKEN>`; to run anything you
must provide your own values through environment variables or local config, as
described in each README.
