import platform

import pytest

from linux_errno import Arch, Errno


@pytest.mark.parametrize(
    ("error", "name", "aliases"),
    [
        (Errno.x86(35), "EDEADLK", ("EDEADLOCK",)),
        (Errno.alpha(35), "EAGAIN", ("EWOULDBLOCK",)),
        (Errno.alpha(11), "EDEADLK", ("EDEADLOCK",)),
        (Errno.mips(45), "EDEADLK", ()),
        (Errno.mips(56), "EDEADLOCK", ()),
        (Errno.mips(1133), "EDQUOT", ()),
        (Errno.parisc(239), "ECONNREFUSED", ("EREFUSED",)),
        (Errno.parisc(253), "ECANCELLED", ("ECANCELED",)),
        (Errno.powerpc(35), "EDEADLK", ()),
        (Errno.powerpc(58), "EDEADLOCK", ()),
        (Errno.sparc(78), "EDEADLK", ()),
        (Errno.sparc(108), "EDEADLOCK", ()),
    ],
)
def test_symbols(error: Errno, name: str, aliases: tuple[str, ...]) -> None:
    assert error.name == name
    assert error.aliases == aliases


@pytest.mark.parametrize(
    ("machine", "architecture"),
    [
        ("ppc64le", "powerpc64"),
        ("PowerPC", "powerpc"),
        ("mips64el", "mips64"),
        ("MIPS", "mips"),
        ("sparc64", "sparc64"),
        ("alpha", "alpha"),
        ("hppa", "parisc"),
        ("parisc64", "parisc"),
        ("x86_64", "x86_64"),
        ("aarch64", "aarch64"),
        ("armv7l", "arm"),
    ],
)
def test_native(
    monkeypatch: pytest.MonkeyPatch, machine: str, architecture: str
) -> None:
    monkeypatch.setattr(platform, "machine", lambda: machine)
    assert Errno.native(246, version="3.13") == Errno.from_arch(
        architecture, 246, version="3.13"
    )


@pytest.mark.parametrize("arch", list(Arch))
def test_named_constructor(arch: Arch) -> None:
    factory = getattr(Errno, arch)
    error = factory(35, version="v5.10.1")
    assert error.architecture is arch
    assert error.version == "5.10"
    assert error == Errno.from_arch(arch.upper(), 35, version="5.10")


def test_removed_generic() -> None:
    assert not hasattr(Errno, "generic")
    with pytest.raises(ValueError, match="Unknown architecture"):
        Errno.from_arch("generic", 1)


def test_unknown_host(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(platform, "machine", lambda: "")
    with pytest.raises(ValueError, match="Unknown architecture"):
        Errno.native(2)


def test_shared_tables() -> None:
    assert (
        Errno.arm(35).name == Errno.aarch64(35).name == Errno.x86(35).name == "EDEADLK"
    )
    assert Errno.mips64(1133).name == "EDQUOT"
    assert Errno.powerpc64(58).name == "EDEADLOCK"
    assert Errno.sparc64(108).name == "EDEADLOCK"
