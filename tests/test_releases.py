import pytest

from linux_errno import Errno


@pytest.mark.parametrize(
    ("number", "name", "before", "after"),
    [
        (246, "EWOULDBLOCK", "3.13", "3.14"),
        (252, "ENOTSUP", "4.18", "4.19"),
        (215, "ENOSYM", "6.6", "6.7"),
        (240, "EREMOTERELEASE", "6.6", "6.7"),
    ],
)
def test_parisc_removals(number: int, name: str, before: str, after: str) -> None:
    assert Errno.parisc(number, version=before).name == name
    assert Errno.parisc(number, version=after).name is None
    assert Errno.parisc(number).name is None


def test_parisc_would_block_became_alias() -> None:
    assert Errno.parisc(11, version="v3.13.9").aliases == ()
    assert Errno.parisc(11, version="3.14").aliases == ("EWOULDBLOCK",)
    assert Errno.x86(11, version="3.13").aliases == ("EWOULDBLOCK",)


@pytest.mark.parametrize(
    "version",
    ["2.6", "3.20", "4.21", "5.20", "6.19", "7.0", "v4", "", "3.1-rc1", "3.1.2.3"],
)
def test_invalid_release(version: str) -> None:
    with pytest.raises(ValueError, match="Linux release"):
        Errno.mips(1, version=version)


@pytest.mark.parametrize(("major", "last"), [(3, 19), (4, 20), (5, 19), (6, 18)])
def test_all_mainline_releases(major: int, last: int) -> None:
    for minor in range(last + 1):
        version = f"{major}.{minor}"
        for factory in (
            Errno.x86,
            Errno.mips,
            Errno.alpha,
            Errno.parisc,
            Errno.powerpc,
            Errno.sparc,
        ):
            error = factory(2, version=f"v{version}.1")
            assert error.version == version
            assert error.name == "ENOENT"
