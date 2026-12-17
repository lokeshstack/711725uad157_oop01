class LibraryError(Exception):
    """Anything that goes wrong in the library."""


class NotAvailableError(LibraryError):
    """Raised when an item has no available copies."""


class LimitReachedError(LibraryError):
    """Raised when a member cannot borrow more books."""
