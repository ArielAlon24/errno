from linux_errno import Arch, Errno, ErrnoName
from linux_errno._data import TABLES


def test_architecture_and_symbols() -> None:
    error = Errno.from_arch(Arch.X86_64, 11)
    assert error.architecture is Arch.X86_64
    assert error.name is ErrnoName.EAGAIN
    assert error.aliases[0] is ErrnoName.EWOULDBLOCK
    assert error == Errno.from_arch("amd64", 11)
    assert str(error.architecture) == "x86_64"
    assert str(error.name) == "EAGAIN"


def test_historical_symbols() -> None:
    assert Errno.parisc(215, version="6.6").name is ErrnoName.ENOSYM
    assert Errno.parisc(215, version="6.7").name is None
    assert Errno.parisc(246, version="3.13").name is ErrnoName.EWOULDBLOCK


def test_all_symbols_have_distinct_members() -> None:
    symbols = {
        symbol
        for versions in TABLES.values()
        for table in versions.values()
        for names in table.values()
        for symbol in names
    }
    assert {member.value for member in ErrnoName} == symbols
    assert all(member.name == member.value for member in ErrnoName)
