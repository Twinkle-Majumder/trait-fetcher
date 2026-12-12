from datetime import datetime
from enum import StrEnum
from pydantic import BaseModel


class Status(StrEnum):
    OK = "ok"
    # TODO: add 4 more: server returned an error, no answer at all,
    # robots.txt said no, response wasn't HTML
    HTTP_ERROR = "http_error"
    NETWORK_ERROR = "network_error"
    BLOCKED_BY_ROBOTS = "blocked_by_robots"
    NOT_HTML = "not_html"


class Page(BaseModel):
    url: str
    status: Status
    http_status: int | None = None
    # TODO required: status, attempts, elapsed_ms, fetched_at
    # TODO optional: http_status, final_url, title, text, error
    # TODO: word_count, default 0
    elapsed_ms: int
    fetched_at: datetime
    final_url: str | None = None
    title: str | None = None
    text: str | None = None
    error: str | None = None
    word_count: int = 0
    attempts: int

