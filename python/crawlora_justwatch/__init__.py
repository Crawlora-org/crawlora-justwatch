"""Typed JustWatch client for the Crawlora hosted API."""

from .platform import JustWatchClient, AsyncJustWatchClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = JustWatchClient
AsyncClient = AsyncJustWatchClient
__version__ = '0.1.0'
DISPLAY_NAME = 'JustWatch'
PLATFORM = 'justwatch'
CONTRACT_REVISION = 'sha256:8da25c747f90a4f836c0ee004b691a70d54a507526b216064c7256c12ad07d8f'

__all__ = [
    "JustWatchClient", "AsyncJustWatchClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
