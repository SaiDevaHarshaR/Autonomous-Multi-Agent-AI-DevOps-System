def analyze_metrics(metrics):
    # simple anomaly detection
    if metrics["cpu"] > 80:
        return "High CPU usage detected"
    return "Metrics normal"