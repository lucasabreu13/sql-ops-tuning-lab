from __future__ import annotations

from .models import QueryMetric, TuningRecommendation


def parse_metrics(payload: dict) -> list[QueryMetric]:
    return [
        QueryMetric(
            name=item["name"],
            table=item["table"],
            filters=item.get("filters", []),
            avg_duration_ms=item["avg_duration_ms"],
            logical_reads=item["logical_reads"],
            calls_per_hour=item["calls_per_hour"],
        )
        for item in payload.get("queries", [])
    ]


def classify(metric: QueryMetric) -> str:
    score = 0
    if metric.avg_duration_ms >= 700:
        score += 2
    elif metric.avg_duration_ms >= 300:
        score += 1

    if metric.logical_reads >= 100000:
        score += 2
    elif metric.logical_reads >= 30000:
        score += 1

    if metric.calls_per_hour >= 150:
        score += 1

    if score >= 4:
        return "high"
    if score >= 2:
        return "medium"
    return "low"


def suggest_index(metric: QueryMetric) -> str | None:
    if not metric.filters:
        return None
    columns = ", ".join(metric.filters)
    index_name = f"ix_{metric.table}_{'_'.join(metric.filters)}"
    return f"CREATE INDEX {index_name} ON {metric.table} ({columns});"


def analyze(metrics: list[QueryMetric]) -> list[TuningRecommendation]:
    recommendations = []
    for metric in metrics:
        severity = classify(metric)
        reason = (
            f"{metric.avg_duration_ms}ms avg, "
            f"{metric.logical_reads} logical reads, "
            f"{metric.calls_per_hour} calls/hour"
        )
        recommendations.append(TuningRecommendation(metric.name, severity, reason, suggest_index(metric)))
    return recommendations
