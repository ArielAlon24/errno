from linux_errno import Arch, Errno
from linux_errno._data import TABLES
from linux_errno._lookup import table_key
from tools.generate import parse_header


def test_architecture_coverage() -> None:
    assert set(TABLES) == {table_key(a) for a in Arch}


def test_all_generated_entries() -> None:
    for arch in Arch:
        history = TABLES[table_key(arch)]
        assert min(history) == (3, 0)
        for (major, minor), table in history.items():
            symbols: set[str] = set()
            assert len(table) >= 130
            for number, names in table.items():
                assert number > 0
                error = Errno.from_arch(arch, number, version=f"{major}.{minor}")
                assert (error.name, *error.aliases) == names
                assert error.message and error.message != "Unknown error"
                for name in names:
                    assert name.startswith("E")
                    assert name not in symbols
                    symbols.add(name)


def test_header_overrides_aliases_and_kernel_only_limit() -> None:
    source = """
#define EAGAIN 11 /* Try again */
#define EWOULDBLOCK EAGAIN
#undef EAGAIN
#define EAGAIN 35 /* Try again */
#define EDEADLK 11 /* Deadlock */
#define EMAXERRNO 35
"""
    messages: dict[str, str] = {}
    assert parse_header(source, messages) == {
        11: ("EDEADLK",),
        35: ("EAGAIN", "EWOULDBLOCK"),
    }
    assert messages == {"EAGAIN": "Try again", "EDEADLK": "Deadlock"}


def test_forward_alias_uses_target_message() -> None:
    source = """
#define EREFUSED ECONNREFUSED
#define ECONNREFUSED 239 /* Connection refused */
"""
    messages: dict[str, str] = {}
    assert parse_header(source, messages) == {239: ("ECONNREFUSED", "EREFUSED")}
    error = Errno.parisc(239, version="3.0")
    assert error.name == "ECONNREFUSED"
    assert error.aliases == ("EREFUSED",)
    assert error.message == "Connection refused"
