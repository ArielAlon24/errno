from dataclasses import FrozenInstanceError
from typing import Any

import pytest

from linux_errno import Errno


def test_default_lookup() -> None:
    error = Errno.x86(2)
    assert error == Errno.from_arch("x86", 2)
    assert error.architecture == "x86"
    assert error.version == "6.18"
    assert error.name == "ENOENT"
    assert error.aliases == ()
    assert int(error) == error.number == 2
    assert error.message == "No such file or directory"
    assert str(error) == "ENOENT (2): No such file or directory"


def test_value_semantics() -> None:
    error = Errno.mips(141)
    assert str(error) == "EINIT (141): Reserved"
    assert error != Errno.x86(141)
    assert error != Errno.mips(141, version="4.0")
    assert len({error, Errno.mips(141, version="v6.18.2")}) == 1
    with pytest.raises(FrozenInstanceError):
        error.number = 42  # ty: ignore[invalid-assignment]


@pytest.mark.parametrize("number", [-1, 0, 41, 58, 141, 99999])
def test_unknown_number(number: int) -> None:
    error = Errno.x86(number)
    assert error.name is None
    assert error.aliases == ()
    assert error.message == "Unknown error"
    assert int(error) == number
    assert str(error) == f"UNKNOWN ({number}): Unknown error"


@pytest.mark.parametrize("number", [True, False, 2.0, "2", None, []])
def test_invalid_number(number: Any) -> None:
    with pytest.raises(TypeError, match="integer"):
        Errno.mips(number)


def test_invalid_architecture() -> None:
    arch: Any = "unknown"
    with pytest.raises(ValueError, match="Unknown architecture"):
        Errno.from_arch(arch, 2)


@pytest.mark.parametrize("args", [(), (2,), (2, "arm")])
def test_direct_construction_is_disabled(args: tuple[Any, ...]) -> None:
    with pytest.raises(TypeError):
        Errno(*args)  # ty: ignore[missing-argument]
