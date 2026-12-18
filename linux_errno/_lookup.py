"""Map architecture names to Linux errno tables."""

from ._arch import Arch
from ._data import TABLES, ErrnoName
from ._release import Release

_MACHINE_NAMES: dict[str, Arch] = {
    "amd64": Arch.X86_64,
    "i386": Arch.X86,
    "i486": Arch.X86,
    "i586": Arch.X86,
    "i686": Arch.X86,
    "ppc": Arch.POWERPC,
    "ppc64": Arch.POWERPC64,
    "ppc64le": Arch.POWERPC64,
    "powerpc64le": Arch.POWERPC64,
    "hppa": Arch.PARISC,
    "parisc64": Arch.PARISC,
    "mipsel": Arch.MIPS,
    "mips64el": Arch.MIPS64,
    "aarch64_be": Arch.AARCH64,
    "arm64e": Arch.ARM64,
    "armeb": Arch.ARM,
    "or1k": Arch.OPENRISC,
    "sparc64v": Arch.SPARC64,
    "sh4": Arch.SH,
    "sh4a": Arch.SH,
    "sh3": Arch.SH,
}


def resolve_architecture(arch: Arch | str) -> Arch:
    if isinstance(arch, Arch):
        return arch
    key = arch.lower()
    if key.startswith(("armv5", "armv6", "armv7", "armv8")):
        return Arch.ARM
    if key in _MACHINE_NAMES:
        return _MACHINE_NAMES[key]
    try:
        return Arch(key)
    except ValueError:
        raise ValueError(f"Unknown architecture: {arch!r}") from None


def table_key(architecture: Arch) -> str:
    """Only five Linux architecture families override asm-generic/errno.h."""
    if architecture in ("mips64", "powerpc64", "sparc64"):
        return architecture.removesuffix("64")
    if architecture in ("alpha", "mips", "parisc", "powerpc", "sparc"):
        return architecture
    return "generic"


def names_for(
    number: int, architecture: Arch, release: Release
) -> tuple[ErrnoName, ...]:
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("errno must be an integer")
    history = TABLES[table_key(architecture)]
    since = max(start for start in history if start <= release)
    return tuple(ErrnoName(name) for name in history[since].get(number, ()))
