from datetime import datetime
from enum import StrEnum
from pydantic import BaseModel


class Status(StrEnum):
    OK = "ok"
    # TODO: add 4 more: server returned an error, no answer at all,
    # robots.txt said no, response wasn't HTML


class Page(BaseModel):
    url: str
    # TODO required: status, attempts, elapsed_ms, fetched_at
    # TODO optional: http_status, final_url, title, text, error
    # TODO: word_count, default 0
