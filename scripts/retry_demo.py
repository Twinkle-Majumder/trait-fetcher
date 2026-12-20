import asyncio, httpx
from trait_fetcher.fetcher import get_with_retry

async def run(name, handler):
    calls, waits = [0], []
    def h(req):
        calls[0] += 1
        return handler(calls[0])
    async def fake_sleep(s): waits.append(round(s, 2))
    async with httpx.AsyncClient(transport=httpx.MockTransport(h)) as c:
        r = await get_with_retry(c, "http://x.com", sleep=fake_sleep)
    print(f"{name}: status={r.status_code if r else None} calls={calls[0]} waits={waits}")

async def main():
    await run("flaky", lambda n: httpx.Response(503) if n <= 2 else httpx.Response(200))
    await run("404", lambda n: httpx.Response(404))
    await run("429", lambda n: httpx.Response(429, headers={"Retry-After": "1"}) if n == 1 else httpx.Response(200))
    await run("always503", lambda n: httpx.Response(503))

asyncio.run(main())