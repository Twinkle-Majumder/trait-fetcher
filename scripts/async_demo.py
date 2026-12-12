import asyncio
import time

import httpx

URLS = [
    "https://docs.python.org/3/library/asyncio.html",
    "https://docs.python.org/3/library/json.html",
    "https://docs.python.org/3/library/os.html",
    "https://docs.python.org/3/library/re.html",
    "https://docs.python.org/3/library/sys.html",
]


def one_by_one() -> float:
    start = time.perf_counter()
    with httpx.Client() as client:
        for url in URLS:
            client.get(url)  # yahan har baar rukna padta hai
    return time.perf_counter() - start


async def all_at_once() -> float:
    start = time.perf_counter()
    async with httpx.AsyncClient() as client:
        tasks = [client.get(url) for url in URLS]
        await asyncio.gather(*tasks)
    return time.perf_counter() - start


if __name__ == "__main__":
    print(f"one by one:  {one_by_one():.2f}s")
    print(f"all at once: {asyncio.run(all_at_once()):.2f}s")
