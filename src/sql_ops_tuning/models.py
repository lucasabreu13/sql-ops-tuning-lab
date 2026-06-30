from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class QueryMetric:
    name: str
    table: str
    filters: list[str]
    avg_duration_ms: int
    logical_reads: int
    calls_per_hour: int


@dataclass(frozen=True)
class TuningRecommendation:
    query_name: str
    severity: str
    reason: str
    suggested_index: str | None
