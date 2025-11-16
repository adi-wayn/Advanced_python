"""Decorator factory module - provides the factory for creating timed cache decorators."""

import asyncio
from typing import Callable

from cache_strategy import CacheStrategy, SimpleCache
from function_wrapper import SyncFunctionWrapper, AsyncFunctionWrapper


class TimedCacheFactory:
    """Factory for creating timed cache decorators."""
    
    def __init__(self, cache_strategy: CacheStrategy = None):
        self.cache_strategy = cache_strategy or SimpleCache()
    
    def create_wrapper(self, func: Callable) -> Callable:
        """Create appropriate wrapper based on function type."""
        if asyncio.iscoroutinefunction(func):
            wrapper = AsyncFunctionWrapper(func, self.cache_strategy)
            return wrapper.__call__
        else:
            wrapper = SyncFunctionWrapper(func, self.cache_strategy)
            return wrapper
    
    def __call__(self, func: Callable) -> Callable:
        """Make factory callable as a decorator."""
        return self.create_wrapper(func)


# Default instance for use as decorator
timed_cache = TimedCacheFactory()
