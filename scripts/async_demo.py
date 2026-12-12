import asyncio
import time

import httpx

NAMES = [
    "asyncio", "json", "os", "re", "sys",
    "math", "random", "time", "datetime", "collections",
    "itertools", "functools", "pathlib", "typing", "logging",
    "argparse", "subprocess", "threading", "csv", "heapq",
]
URLS = [f"https://docs.python.org/3/library/{name}.html" for name in NAMES]


def one_by_one() -> float:
    start = time.perf_counter()
    with httpx.Client() as client:
        for url in URLS:
            client.get(url)  # yahan har baar rukna padta hai
    return time.perf_counter() - start

async def fetch(client: httpx.AsyncClient, url: str, limit: asyncio.Semaphore):
    async with limit:
        return await client.get(url)

async def all_at_once() -> float:
    start = time.perf_counter()
    limit = asyncio.Semaphore(5)                                 # badlav 1
    async with httpx.AsyncClient() as client:
        tasks = [fetch(client, url, limit) for url in URLS]      # badlav 2
        await asyncio.gather(*tasks)
    return time.perf_counter() - start

if __name__ == "__main__":
    for i in range(3):
        seq = one_by_one()
        par = asyncio.run(all_at_once())
        print(f"run {i + 1} | one by one: {seq:.2f}s | all at once: {par:.2f}s")
