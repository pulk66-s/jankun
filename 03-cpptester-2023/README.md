# CppTester

## Table of Contents

- [About](#about)
- [Getting Started](#getting_started)
- [Installation](#installation)
- [Usage](#usage)
- [Documentation](#documentation)

## About <a name = "about"></a>

This is a full-featured C++ tester, designed to test all program functions.

CppTester (July–September 2023) is a small C++17 test runner with a Mocha/Chai-style
fluent API. You pass it your sources and test files; it compiles them together with its
own runtime using `g++`, runs the resulting binary and exits with the number of failed tests.

Features, as implemented:

- `Test(group, name) { ... }` and `TestBinary(group, name, path) { ... }` macros that
  self-register through `__attribute__((constructor))` ([`includes/Tests/TestsMacro.hpp`](includes/Tests/TestsMacro.hpp)).
  Tests are grouped into suites by source file.
- Value assertions: `expect(value).to.be.equal(x)`, `gt` / `greaterThan`, `gte`,
  `lt`, `lte` (and long names), `null()`; `std::string` equality is supported.
  A failed assertion throws an `AssertError`, which the runner catches and reports.
- Binary-file assertions: `expectBin(bin).memory(addr).to.be.equal(byte)` checks a byte
  of a file loaded from disk (out-of-range addresses raise an `OutOfRangeError`).
- Coloured per-suite report (`x/y tests succeed`) and a process exit code equal to the
  number of failed tests.
- Flags `--sources`, `--includes`, `--libs`, `--debug` (adds `-g3 -fsanitize=address`).

## Getting Started <a name = "getting_started"></a>

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

The installation processus is for Centos with dnf, it can changes depending on your OS and package manager.

g++

```bash
sudo dnf install g++
```

make

```bash
sudo dnf install make
```

## Installation <a name="installation"></a>

### Centos / Fedora

You need to have sudo rights
```bash
./scripts/install/centos.sh     # or ./scripts/install/fedora.sh
```

The script runs `make re`, then installs the `CppTester` binary in `/usr/bin`, the
runtime sources (`src/Tests`) in `/lib/CppTester/` and the headers in
`/usr/include/CppTester/`. To use a different location for the runtime sources, set
the `CPP_MOCHA_SRC_DIR` environment variable or pass `--sources <dir>`.

To only build the binary in place: `make`.

## Usage <a name = "usage"></a>

```bash
CppTester [--sources <dir>] [--includes <dir>]... [--libs <lib>]... [--debug] <files.cpp>...
```

Every non-flag argument is a source file to compile with the tests. CppTester builds a
temporary `./cpptester` binary in the current directory, runs it and removes it.

Example from [`tests/functions/return_value`](tests/functions/return_value)
(`make run_tests` there runs `CppTester ./int.cpp ./tests/testInt.cpp`):

```cpp
#include "./../int.hpp"
#include <CppTester/Tests.hpp>
#include <CppTester/Assert.hpp>

Test(test_int, basic) {
    expect(add(3, 4)).to.be.equal(7);
}
```

Binary test from [`tests/binary/memory/basicMemoryTest.cpp`](tests/binary/memory/basicMemoryTest.cpp),
checking the boot-sector signature of a disk image:

```cpp
TestBinary(boot_sector, boot_number, bin/boot.bin) {
    expectBin(bin).memory(510).to.be.equal(0x55);
    expectBin(bin).memory(511).to.be.equal(0xAA);
}
```

### Known limitations

- All tests run in the same process; a crash in tested code stops the run (no fork,
  signal handling or timeouts).
- In [`includes/Tests/Assert/Be.hpp`](includes/Tests/Assert/Be.hpp), `gte`, `lt` and
  `lte` all use the same `>` comparison as `gt`, so only `equal`, `gt` and `null`
  behave as their names say.

## Documentation <a name = "documentation"></a>

All the documentation is in the `/doc` folder. See [Here](./doc/README.md) to navigate in the documentation.
