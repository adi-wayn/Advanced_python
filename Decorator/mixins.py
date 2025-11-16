"""Mixins module - provides reusable mixin classes."""

import time


class TimingMixin:
    """Mixin to add timing functionality."""
    
    @staticmethod
    def get_execution_time(start: float, end: float) -> float:
        """Calculate execution time between two timestamps."""
        return end - start
    
    def _log_execution_time(self, func_name: str, elapsed: float) -> None:
        """Log function execution time."""
        print(f"{func_name} took {elapsed:.6f} seconds")


class CacheMixin:
    """Mixin to add cache-related functionality."""
    
    def _handle_cache_hit(self, key, cache_strategy) -> tuple:
        """Handle cache hit and return (found, value)."""
        found, value = cache_strategy.get(key)
        if found:
            print(f"[CACHE HIT] {self.func_name}{key}")
            return found, value
        return False, None
