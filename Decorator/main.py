"""Main decorator module - provides the primary entry point."""

import time
import asyncio
from decorator_factory import timed_cache

__all__ = ['timed_cache']


@timed_cache
def slow_add(a, b):
    time.sleep(1)
    return a + b


@timed_cache
async def async_slow_add(a, b):
    await asyncio.sleep(1)
    return a + b


if __name__ == "__main__":
    # Test sync function
    print("=== Testing sync function ===")
    print(slow_add(1, 2))
    print(slow_add(1, 2))
    
    # Test async function
    print("\n=== Testing async function ===")
    async def test_async():
        print(await async_slow_add(5, 3))
        print(await async_slow_add(5, 3))
    
    asyncio.run(test_async())