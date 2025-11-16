"""Cache strategy module - provides different caching implementations."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Tuple


class CacheStrategy(ABC):
    """Abstract base class for cache strategies."""
    
    def __init__(self):
        self.cache: Dict[Any, Any] = {}
    
    @abstractmethod
    def get(self, key: Any) -> Tuple[bool, Any]:
        """Get value from cache. Returns (found, value)."""
        pass
    
    @abstractmethod
    def set(self, key: Any, value: Any) -> None:
        """Set value in cache."""
        pass


class SimpleCache(CacheStrategy):
    """Simple in-memory cache implementation."""
    
    def get(self, key: Any) -> Tuple[bool, Any]:
        if key in self.cache:
            return True, self.cache[key]
        return False, None
    
    def set(self, key: Any, value: Any) -> None:
        self.cache[key] = value
