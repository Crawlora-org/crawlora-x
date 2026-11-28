"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class XClient(CrawloraClient):
    """Synchronous X API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-x-python/0.1.0')
        super().__init__(*args, **kwargs)

    def post(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('x-post', params, response_type=response_type, timeout=timeout, headers=headers)

    def post_detail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('x-post-detail', params, response_type=response_type, timeout=timeout, headers=headers)

    def profile(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('x-profile', params, response_type=response_type, timeout=timeout, headers=headers)

    def profile_highlights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('x-profile-highlights', params, response_type=response_type, timeout=timeout, headers=headers)

    def profile_posts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('x-profile-posts', params, response_type=response_type, timeout=timeout, headers=headers)

    def trending(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('x-trending', params, response_type=response_type, timeout=timeout, headers=headers)

    def trends(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('x-trends', params, response_type=response_type, timeout=timeout, headers=headers)

    def trends_locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('x-trends-locations', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncXClient(AsyncCrawloraClient):
    """Asynchronous X API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-x-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def post(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('x-post', params, response_type=response_type, timeout=timeout, headers=headers)

    async def post_detail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('x-post-detail', params, response_type=response_type, timeout=timeout, headers=headers)

    async def profile(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('x-profile', params, response_type=response_type, timeout=timeout, headers=headers)

    async def profile_highlights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('x-profile-highlights', params, response_type=response_type, timeout=timeout, headers=headers)

    async def profile_posts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('x-profile-posts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trending(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('x-trending', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trends(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('x-trends', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trends_locations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('x-trends-locations', params, response_type=response_type, timeout=timeout, headers=headers)
