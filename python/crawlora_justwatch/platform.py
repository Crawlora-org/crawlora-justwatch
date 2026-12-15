"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class JustWatchClient(CrawloraClient):
    """Synchronous JustWatch API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-justwatch-python/0.1.0')
        super().__init__(*args, **kwargs)

    def age_certifications(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-age-certifications', params, response_type=response_type, timeout=timeout, headers=headers)

    def discover(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-discover', params, response_type=response_type, timeout=timeout, headers=headers)

    def episode_by_id(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-episode-by-id', params, response_type=response_type, timeout=timeout, headers=headers)

    def episode_offers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-episode-offers', params, response_type=response_type, timeout=timeout, headers=headers)

    def genre_titles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-genre-titles', params, response_type=response_type, timeout=timeout, headers=headers)

    def genres(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-genres', params, response_type=response_type, timeout=timeout, headers=headers)

    def monetization_titles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-monetization-titles', params, response_type=response_type, timeout=timeout, headers=headers)

    def new(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-new', params, response_type=response_type, timeout=timeout, headers=headers)

    def popular(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-popular', params, response_type=response_type, timeout=timeout, headers=headers)

    def provider_titles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-provider-titles', params, response_type=response_type, timeout=timeout, headers=headers)

    def providers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-providers', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def season_by_id(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-season-by-id', params, response_type=response_type, timeout=timeout, headers=headers)

    def season_episodes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-season-episodes', params, response_type=response_type, timeout=timeout, headers=headers)

    def show_seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-show-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    def title(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-title', params, response_type=response_type, timeout=timeout, headers=headers)

    def title_analysis(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-title-analysis', params, response_type=response_type, timeout=timeout, headers=headers)

    def title_by_id(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-title-by-id', params, response_type=response_type, timeout=timeout, headers=headers)

    def title_media(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-title-media', params, response_type=response_type, timeout=timeout, headers=headers)

    def title_offers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-title-offers', params, response_type=response_type, timeout=timeout, headers=headers)

    def title_similar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('justwatch-title-similar', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncJustWatchClient(AsyncCrawloraClient):
    """Asynchronous JustWatch API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-justwatch-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def age_certifications(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-age-certifications', params, response_type=response_type, timeout=timeout, headers=headers)

    async def discover(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-discover', params, response_type=response_type, timeout=timeout, headers=headers)

    async def episode_by_id(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-episode-by-id', params, response_type=response_type, timeout=timeout, headers=headers)

    async def episode_offers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-episode-offers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def genre_titles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-genre-titles', params, response_type=response_type, timeout=timeout, headers=headers)

    async def genres(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-genres', params, response_type=response_type, timeout=timeout, headers=headers)

    async def monetization_titles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-monetization-titles', params, response_type=response_type, timeout=timeout, headers=headers)

    async def new(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-new', params, response_type=response_type, timeout=timeout, headers=headers)

    async def popular(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-popular', params, response_type=response_type, timeout=timeout, headers=headers)

    async def provider_titles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-provider-titles', params, response_type=response_type, timeout=timeout, headers=headers)

    async def providers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-providers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def season_by_id(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-season-by-id', params, response_type=response_type, timeout=timeout, headers=headers)

    async def season_episodes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-season-episodes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def show_seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-show-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    async def title(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-title', params, response_type=response_type, timeout=timeout, headers=headers)

    async def title_analysis(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-title-analysis', params, response_type=response_type, timeout=timeout, headers=headers)

    async def title_by_id(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-title-by-id', params, response_type=response_type, timeout=timeout, headers=headers)

    async def title_media(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-title-media', params, response_type=response_type, timeout=timeout, headers=headers)

    async def title_offers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-title-offers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def title_similar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('justwatch-title-similar', params, response_type=response_type, timeout=timeout, headers=headers)
