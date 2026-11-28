"""Typed X client for the Crawlora hosted API."""

from .platform import XClient, AsyncXClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = XClient
AsyncClient = AsyncXClient
__version__ = '0.1.0'
DISPLAY_NAME = 'X'
PLATFORM = 'x'
CONTRACT_REVISION = 'sha256:cef9954c8e714f1fc0ae5c08ebb1e6945cd5bed1f682d5e83bbdf71b87dff13b'

__all__ = [
    "XClient", "AsyncXClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
