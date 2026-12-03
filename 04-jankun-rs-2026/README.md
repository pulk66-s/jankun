# jankun (Rust) — a manifest-driven tester for shell projects

A black-box test runner written in Rust in March 2026. Instead of linking into the code
under test like a unit-test framework, it runs a compiled program in a child process,
feeds it input on stdin and checks its exit status, stdout and stderr. Tests are described
in a JSON manifest, so adding a test case means editing data, not code.

The repository ships two manifests for a minimal Unix shell project ("minishell"):
[`tests/minishell1.json`](tests/minishell1.json) (47 tests) and
[`tests/minishell2.json`](tests/minishell2.json) (71 tests, adding pipes, redirections
and separators).

## How it works

- [`src/manifest.rs`](src/manifest.rs) reads the manifest with `serde_json` and builds a
  test suite from every entry of every skill's `output` array.
- [`src/bin.rs`](src/bin.rs) spawns the program under test — **`./mysh` in the current
  directory** — writes the test's `stdin` to it and collects stdout, stderr and exit code.
  An exit code of `-1` is recorded when the process has no exit code (killed by a signal).
- [`src/test.rs`](src/test.rs) runs the optional `setup` command with `sh -c`, executes
  the test, checks the result, then runs the optional `clean` command. Assignments found
  in `setup` (`export KEY=value` or `KEY=value`, separated by `;`) are also passed as
  environment variables to the program under test.
- Checks happen in order — exit status, then stdout, then stderr — and the first failure
  is reported. `expected` and `expected_err` are **regular expressions** (Rust `regex`,
  unanchored unless you use `^` / `$`). Before compiling the regex, `$VAR`, `${VAR}` and
  `$(command)` in it are expanded by running them through the shell under test and
  inserting the regex-escaped result, so an expectation can say "whatever `pwd` prints".
- [`src/trace.rs`](src/trace.rs) prints every line of the report and saves it to
  `trace-pedago.txt`: per-test command, captured output, ✅/❌ verdicts, then totals
  (passed / failed / errors) and the list of failed tests with their reason.
- The process exits with status `1` if any test failed or errored, `0` otherwise, so it
  can gate a CI job.

## Manifest format

```json
{
  "module": "...",
  "project": "minishell1",
  "skills": {
    "01 - basic tests": {
      "traceTypes": ["basic"],
      "weight": 1,
      "output": [
        {
          "name": "Simple exec",
          "stdin": ["pwd", "id"],
          "expected": "^$PWD\\n$(id)",
          "expect_status_code": 0
        }
      ]
    }
  }
}
```

| Test field | Type | Meaning |
|---|---|---|
| `name` | string, required | test name used in the report |
| `stdin` | string or array of strings | input sent to the program; array items are joined with `\n` |
| `expected` | regex | must match stdout (trailing newlines trimmed) |
| `expected_err` | regex | must match stderr |
| `expect_status_code` | integer | expected exit code (e.g. `139` for a segfault) |
| `setup` / `clean` | shell command | run with `sh -c` before / after the test |

`module`, `project`, `traceTypes` and `weight` are present in the manifests but not used
by the runner yet.

A few entries from `tests/minishell1.json`:

```json
{
  "name": "run simple commands",
  "setup": "./tests/basic_minishell_setup.sh setup",
  "clean": "./tests/basic_minishell_setup.sh clean",
  "stdin": ["cat /etc/resolv.conf", "ls -l folder", "pwd"],
  "expected": "$(cat /etc/resolv.conf)\\n$(ls -l folder)\\n$PWD",
  "expect_status_code": 0
},
{
  "name": "Bin not compatible: this test depends on a relative path execution",
  "setup": "export TERM=xterm; PATH='/bin:/usr/bin'",
  "stdin": ["./tests/notc"],
  "expected_err": "\\./tests/notc: Exec format error\\. Binary file not executable\\.",
  "expect_status_code": 1
}
```

Fixtures in [`tests/`](tests/): `basic_minishell_setup.sh` creates and removes a small
directory tree and data files; `notc` is an ELF file with a corrupted magic number, used
to test "Exec format error" handling. Some tests reference a `tests/segf` program (a binary
that segfaults) which is not included and must be provided by the project under test.

## Build and run

```bash
cargo build --release
```

Then, from the root of the shell project being graded (where `./mysh` is built and the
`tests/` fixtures are available):

```bash
/path/to/target/release/jankun tests/minishell1.json
echo $?          # 0 if everything passed, 1 otherwise
cat trace-pedago.txt
```

## Limitations

- The binary name `./mysh` is hard-coded.
- No per-test timeout: a program that never exits blocks the run.
- Tests run sequentially, and `weight` is not yet turned into a score.
