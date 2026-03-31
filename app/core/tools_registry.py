TOOLS = {
    "analyze_logs": lambda logs, metrics, issue: logs,
    "analyze_metrics": lambda logs, metrics, issue: metrics,
    "query_memory": lambda logs, metrics, issue: issue
}