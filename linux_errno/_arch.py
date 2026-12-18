"""Supported CPU architectures."""

from enum import Enum


class Arch(str, Enum):
    """Linux architecture names accepted by Errno.from_arch."""

    __str__ = str.__str__

    AARCH64 = "aarch64"
    ALPHA = "alpha"
    ARC = "arc"
    ARM = "arm"
    ARM64 = "arm64"
    CSKY = "csky"
    HEXAGON = "hexagon"
    LOONGARCH = "loongarch"
    LOONGARCH64 = "loongarch64"
    M68K = "m68k"
    MICROBLAZE = "microblaze"
    MIPS = "mips"
    MIPS64 = "mips64"
    NIOS2 = "nios2"
    OPENRISC = "openrisc"
    PARISC = "parisc"
    POWERPC = "powerpc"
    POWERPC64 = "powerpc64"
    RISCV = "riscv"
    RISCV32 = "riscv32"
    RISCV64 = "riscv64"
    S390 = "s390"
    S390X = "s390x"
    SH = "sh"
    SPARC = "sparc"
    SPARC64 = "sparc64"
    UM = "um"
    X86 = "x86"
    X86_64 = "x86_64"
    XTENSA = "xtensa"
