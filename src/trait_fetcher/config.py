from dataclasses import dataclass


# TODO: make this a frozen, slotted dataclass
@dataclass(frozen=True, slots=True)
class FetchConfig:
    # TODO: concurrency, per_host_rps, timeout_s, max_attempts,
    # backoff_base_s, backoff_cap_s, clean_workers, respect_robots, user_agent
    # Give each a type AND a default.
    concurrency: int = 10
    per_host_rps: float	= 10.0
    timeout_s: float = 10.0
    max_attempts: int = 4
    backoff_base_s: float = 0.5
    backoff_cap_s: float = 8.0
    clean_workers: int = 4
    respect_robots: bool = True
    user_agent: str = "trait"