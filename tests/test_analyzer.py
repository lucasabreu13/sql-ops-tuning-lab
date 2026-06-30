from sql_ops_tuning.analyzer import analyze, classify, parse_metrics, suggest_index
from sql_ops_tuning.models import QueryMetric


def test_classify_marks_expensive_query_as_high():
    metric = QueryMetric("orders", "orders", ["status"], 900, 160000, 200)

    assert classify(metric) == "high"


def test_suggest_index_uses_filter_columns():
    metric = QueryMetric("orders", "orders", ["status", "created_at"], 900, 160000, 200)

    assert suggest_index(metric) == "CREATE INDEX ix_orders_status_created_at ON orders (status, created_at);"


def test_parse_and_analyze_payload():
    metrics = parse_metrics({"queries": [{"name": "q1", "table": "orders", "filters": ["status"], "avg_duration_ms": 10, "logical_reads": 100, "calls_per_hour": 1}]})

    recommendations = analyze(metrics)

    assert recommendations[0].severity == "low"
