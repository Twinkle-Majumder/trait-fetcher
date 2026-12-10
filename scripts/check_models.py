from datetime import UTC, datetime
from pydantic import ValidationError
from trait_fetcher.config import FetchConfig
from trait_fetcher.models import Page, Status

page = Page(url="https://example.com", status=Status.OK, attempts=1,
            elapsed_ms=120, fetched_at=datetime.now(UTC))
print(page.model_dump_json(indent=2))

try:
    Page(url="x", status="okay", attempts="two", elapsed_ms=1, fetched_at=datetime.now(UTC))
except ValidationError as e:
    print(e)  # expect exactly 2 errors

try:
    FetchConfig().timeout_s = 99
    print("FAIL: config is not frozen")
except AttributeError:
    print("PASS: config is frozen")
