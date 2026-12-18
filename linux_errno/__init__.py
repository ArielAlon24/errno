"""Architecture-aware Linux errno lookup."""

from ._arch import Arch
from ._data import ErrnoName
from ._errno import Errno

__all__ = ["Arch", "Errno", "ErrnoName"]
