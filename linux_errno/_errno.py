"""Public Linux errno value type."""

import platform
from dataclasses import InitVar, dataclass

from ._arch import Arch
from ._data import MESSAGES, ErrnoName
from ._lookup import names_for, resolve_architecture
from ._release import LATEST, parse_release

_FACTORY = object()


@dataclass(frozen=True, slots=True, kw_only=True)
class Errno:
    """An immutable Linux error decoded by a named constructor or from_arch().

    Attributes:
        number: Original integer, preserved even when the kernel has no matching symbol.
        architecture: Selected Arch member, such as Arch.ARM or Arch.X86_64.
            Machine aliases such as "amd64" resolve to a supported constructor name.
        version: Mainline Linux release as "major.minor", without a v prefix or patch.
        name: Primary symbol, such as ErrnoName.EAGAIN, or None for an unknown number.
        aliases: Other ErrnoName members sharing this number, excluding the primary
            name. Empty when the number has no aliases or is unknown.
        message: English description from the kernel headers, or "Unknown error".
            Descriptions are shared across releases and independent of locale.
    """

    _factory: InitVar[object]
    number: int
    architecture: Arch
    version: str
    name: ErrnoName | None
    aliases: tuple[ErrnoName, ...]
    message: str

    def __post_init__(self, _factory: object) -> None:
        if _factory is not _FACTORY:
            raise TypeError("Use Errno.from_arch() or a named architecture constructor")

    @classmethod
    def from_arch(
        cls, arch: Arch | str, number: int, *, version: str = LATEST
    ) -> "Errno":
        """Decode a number given a CPU name, for example Errno.from_arch("arm", 2)."""
        architecture = resolve_architecture(arch)
        release = parse_release(version)
        names = names_for(number, architecture, release)
        name = names[0] if names else None
        return cls(
            _factory=_FACTORY,
            number=number,
            architecture=architecture,
            version=f"{release[0]}.{release[1]}",
            name=name,
            aliases=names[1:],
            message=MESSAGES[name] if name else "Unknown error",
        )

    @classmethod
    def native(cls, number: int, *, version: str = LATEST) -> "Errno":
        """Use the host CPU and the requested kernel release."""
        return cls.from_arch(platform.machine(), number, version=version)

    @classmethod
    def aarch64(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.AARCH64, number, version=version)

    @classmethod
    def alpha(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.ALPHA, number, version=version)

    @classmethod
    def arc(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.ARC, number, version=version)

    @classmethod
    def arm(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.ARM, number, version=version)

    @classmethod
    def arm64(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.ARM64, number, version=version)

    @classmethod
    def csky(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.CSKY, number, version=version)

    @classmethod
    def hexagon(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.HEXAGON, number, version=version)

    @classmethod
    def loongarch(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.LOONGARCH, number, version=version)

    @classmethod
    def loongarch64(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.LOONGARCH64, number, version=version)

    @classmethod
    def m68k(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.M68K, number, version=version)

    @classmethod
    def microblaze(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.MICROBLAZE, number, version=version)

    @classmethod
    def mips(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.MIPS, number, version=version)

    @classmethod
    def mips64(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.MIPS64, number, version=version)

    @classmethod
    def nios2(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.NIOS2, number, version=version)

    @classmethod
    def openrisc(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.OPENRISC, number, version=version)

    @classmethod
    def parisc(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.PARISC, number, version=version)

    @classmethod
    def powerpc(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.POWERPC, number, version=version)

    @classmethod
    def powerpc64(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.POWERPC64, number, version=version)

    @classmethod
    def riscv(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.RISCV, number, version=version)

    @classmethod
    def riscv32(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.RISCV32, number, version=version)

    @classmethod
    def riscv64(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.RISCV64, number, version=version)

    @classmethod
    def s390(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.S390, number, version=version)

    @classmethod
    def s390x(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.S390X, number, version=version)

    @classmethod
    def sh(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.SH, number, version=version)

    @classmethod
    def sparc(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.SPARC, number, version=version)

    @classmethod
    def sparc64(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.SPARC64, number, version=version)

    @classmethod
    def um(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.UM, number, version=version)

    @classmethod
    def x86(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.X86, number, version=version)

    @classmethod
    def x86_64(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.X86_64, number, version=version)

    @classmethod
    def xtensa(cls, number: int, *, version: str = LATEST) -> "Errno":
        return cls.from_arch(Arch.XTENSA, number, version=version)

    def __int__(self) -> int:
        return self.number

    def __str__(self) -> str:
        return f"{self.name or 'UNKNOWN'} ({self.number}): {self.message}"
