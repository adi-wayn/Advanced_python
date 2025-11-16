"""Function wrapper module - provides wrapper implementations for sync and async functions."""

import time
import asyncio
import functools
from abc import ABC, abstractmethod
from typing import Callable, Any

from cache_strategy import CacheStrategy
from mixins import TimingMixin, CacheMixin
from utils import make_key


class FunctionWrapper(ABC, TimingMixin, CacheMixin):
    """Abstract base for function wrappers."""
    
    def __init__(self, func: Callable, cache_strategy: CacheStrategy):
        self.func = func
        self.cache_strategy = cache_strategy
        self.func_name = func.__name__
        functools.update_wrapper(self, func)
    
    @abstractmethod
    def __call__(self, *args, **kwargs) -> Any:
        """Call implementation."""
        pass


class SyncFunctionWrapper(FunctionWrapper):
    """Wrapper for synchronous functions."""
    
    def __call__(self, *args, **kwargs) -> Any:
        try:
            key = make_key(args, kwargs)
        except TypeError:
            key = None
        
        # Check cache
        if key is not None:
            found, value = self._handle_cache_hit(key, self.cache_strategy)
            if found:
                return value
        
        # Execute function
        start = time.perf_counter()
        result = self.func(*args, **kwargs)
        end = time.perf_counter()
        
        # Log timing
        self._log_execution_time(self.func_name, self.get_execution_time(start, end))
        
        # Store in cache
        if key is not None:
            self.cache_strategy.set(key, result)
        
        return result


class AsyncFunctionWrapper(FunctionWrapper):
    """Wrapper for asynchronous functions."""
    
    async def __call__(self, *args, **kwargs) -> Any:
        try:
            key = make_key(args, kwargs)
        except TypeError:
            key = None
        
        # Check cache
        if key is not None:
            found, value = self._handle_cache_hit(key, self.cache_strategy)
            if found:
                return value
        
        # Execute function
        start = time.perf_counter()
        result = await self.func(*args, **kwargs)
        end = time.perf_counter()
        
        # Log timing
        self._log_execution_time(self.func_name, self.get_execution_time(start, end))
        
        # Store in cache
        if key is not None:
            self.cache_strategy.set(key, result)
        
        return result
