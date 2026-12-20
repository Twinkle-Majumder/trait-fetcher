import asyncio, json, random
import httpx

RETRYABLE = {429, 500, 502, 503, 504}

def backoff_delay(attempt: int, base: float = 0.5, cap: float = 8.0) -> float:
    return random.uniform(0, min(cap, base * 2 ** attempt))

async def get_with_retry(client, url, max_attempts=4, sleep=asyncio.sleep):
    for attempt in range(max_attempts):
        retry_after = None
        try:
            r = await client.get(url)
            if r.status_code not in RETRYABLE:
                return r                      # success ya 404 jaisa permanent error
            reason = f"http {r.status_code}"
            retry_after = r.headers.get("Retry-After")
        except (httpx.TimeoutException, httpx.TransportError) as e:
            reason = type(e).__name__

        if attempt == max_attempts - 1:
            return None

        delay = float(retry_after) if retry_after else backoff_delay(attempt)

        print(json.dumps({
            "url": url,
            "attempt": attempt + 1,
            "reason": reason,
            "sleep": round(delay, 2),
        }))

        await sleep(delay)
    return None 