# errno

[![CI](https://github.com/ArielAlon24/errno/actions/workflows/ci.yml/badge.svg)](https://github.com/ArielAlon24/errno/actions/workflows/ci.yml)

Decode Linux error numbers on Python 3.10 or newer. Install the local
distribution with `pip install .`. Import `linux_errno` because Python reserves
`errno` for its built-in module.

```python
from linux_errno import Arch, Errno, ErrnoName

error = Errno.from_arch(Arch.X86_64, 11)
assert error.architecture is Arch.X86_64
assert error.name is ErrnoName.EAGAIN
assert error.aliases == (ErrnoName.EWOULDBLOCK,)

print(Errno.mips(141))  # EINIT (141): Reserved
print(Errno.powerpc(58))  # EDEADLOCK (58): File locking deadlock error
assert Errno.arm(35).name == "EDEADLK"
assert Errno.from_arch("aarch64", 2) == Errno.aarch64(2)
error = Errno.native(2)
assert error.name == "ENOENT"
assert int(error) == error.number == 2

assert Errno.parisc(246, version="3.13").name == "EWOULDBLOCK"
assert Errno.parisc(246, version="3.14").name is None
assert Errno.parisc(11, version="3.14").aliases == ("EWOULDBLOCK",)
```

## Constructors

Choose a named constructor such as `Errno.x86(2)`, pass an `Arch` member or a string to `Errno.from_arch("x86", 2)`, or use `Errno.native(2)` to
detect the host CPU. Direct calls to `Errno(...)` raise `TypeError`.
Unknown architectures raise `ValueError`, including unrecognized host CPUs.

Supported constructor names are `aarch64`, `alpha`, `arc`, `arm`, `arm64`,
`csky`, `hexagon`, `loongarch`, `loongarch64`, `m68k`, `microblaze`,
`mips`, `mips64`, `nios2`, `openrisc`, `parisc`, `powerpc`, `powerpc64`,
`riscv`, `riscv32`, `riscv64`, `s390`, `s390x`, `sh`, `sparc`, `sparc64`,
`um`, `x86`, `x86_64`, and `xtensa`.

All constructors accept a keyword such as `version="5.10"`. The default is
Linux 6.18 even for `native`. Tables cover mainline releases 3.0 through
6.18. Version selection tracks errno definitions, including for releases
before a particular CPU port existed. Vendor backports are excluded.

## Read-only fields

Both enums support string comparisons and formatting. Use `Arch("arm")` or
`ErrnoName("ENOENT")` to convert a string to a member. Symbol values are names
because the same number can have different meanings across architectures.

| Field | Meaning |
| --- | --- |
| `number` | Original integer, also returned by `int(error)`. Pass positive errno values. Unmapped inputs are preserved. |
| `architecture` | Selected `Arch` member. Machine aliases such as `amd64` resolve to `x86_64`. |
| `version` | Mainline release used for lookup. For example, `v5.10.2` becomes `5.10`. |
| `name` | Primary kernel symbol, such as `ErrnoName.EAGAIN`, or `None` for an unmapped number. |
| `aliases` | Tuple of additional `ErrnoName` members for the same number. For example, `Errno.x86(11).aliases` is `("EWOULDBLOCK",)`. Otherwise empty. |
| `message` | English kernel header description shared across releases, or `"Unknown error"` for an unmapped number. |

## Development

Use Python 3.11 or newer for development. The library supports Python 3.10+.
The generated Python tables ship inside the package.

```sh
uv sync --locked
uv run ruff check .
uv run ruff format --check .
uv run ty check
uv run pytest
```

Regenerate the tables with
`uv run python tools/generate.py ~/research/linux` from a Linux Git checkout
with release tags. The source files are the generic errno and errno-base
headers and architecture asm/errno.h headers (GPL-2.0 WITH Linux-syscall-note).
