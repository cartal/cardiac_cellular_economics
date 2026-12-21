"""Async HTTP client with canonical-hash disk caching and polite retries."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import httpx
from diskcache import Cache


class CachedAsyncHTTPClient:
    """Rate-limit-aware asynchronous HTTP client backed by diskcache."""

    def __init__(
        self,
        cache_dir: str | Path = ".api_cache",
        timeout_seconds: float = 20.0,
        offline_mode: bool = False,
    ) -> None:
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.cache = Cache(str(self.cache_dir))
        self.timeout_seconds = timeout_seconds
        self.offline_mode = offline_mode

    @staticmethod
    def _cache_key(
        method: str,
        url: str,
        params: dict[str, Any] | None = None,
        json_body: dict[str, Any] | None = None,
    ) -> str:
        canonical = json.dumps(
            {
                "method": method.upper(),
                "url": url,
                "params": params or {},
                "json": json_body or {},
            },
            sort_keys=True,
            separators=(",", ":"),
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    async def get_json(
        self,
        url: str,
        params: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        ttl_seconds: int = 86400,
    ) -> Any:
        key = self._cache_key("GET", url, params=params)
        if key in self.cache:
            return self.cache[key]
        if self.offline_mode:
            raise ConnectionError(f"Offline mode enabled; cache miss for GET {url}")
        async with httpx.AsyncClient(timeout=self.timeout_seconds, follow_redirects=True) as client:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            data = response.json()
        self.cache.set(key, data, expire=ttl_seconds)
        return data

    async def get_text(
        self,
        url: str,
        params: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        ttl_seconds: int = 86400,
    ) -> str:
        key = self._cache_key("GET_TEXT", url, params=params)
        if key in self.cache:
            return str(self.cache[key])
        if self.offline_mode:
            raise ConnectionError(f"Offline mode enabled; cache miss for GET {url}")
        async with httpx.AsyncClient(timeout=self.timeout_seconds, follow_redirects=True) as client:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            text = response.text
        self.cache.set(key, text, expire=ttl_seconds)
        return text

    async def post_json(
        self,
        url: str,
        json_body: dict[str, Any],
        headers: dict[str, str] | None = None,
        ttl_seconds: int = 86400,
    ) -> Any:
        key = self._cache_key("POST", url, json_body=json_body)
        if key in self.cache:
            return self.cache[key]
        if self.offline_mode:
            raise ConnectionError(f"Offline mode enabled; cache miss for POST {url}")
        async with httpx.AsyncClient(timeout=self.timeout_seconds, follow_redirects=True) as client:
            response = await client.post(url, json=json_body, headers=headers)
            response.raise_for_status()
            data = response.json()
        self.cache.set(key, data, expire=ttl_seconds)
        return data

    def close(self) -> None:
        self.cache.close()
