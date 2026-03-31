def fetch_metrics(metrics: dict):
    analysis = []

    if metrics.get("cpu", 0) > 80:
        analysis.append("High CPU usage")

    if metrics.get("memory", 0) > 75:
        analysis.append("Memory pressure")

    return analysis