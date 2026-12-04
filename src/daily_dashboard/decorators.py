import asyncio
import functools
import time

import httpx

TIMINGS = {}


def timer(func):
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return await func(*args, **kwargs)
        finally:
            TIMINGS[func.__name__] = time.perf_counter() - start

    return wrapper


def retry(attempts=3, delay=1.0):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return await func(*args, **kwargs)
                except httpx.HTTPError:
                    if attempt == attempts:
                        raise
                    await asyncio.sleep(delay)

        return wrapper

    return decorator