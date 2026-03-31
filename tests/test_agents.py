from app.agents.logs_agent import analyze_logs

def test_logs():
    logs = "ERROR: DB failed\nWARNING: slow response"
    result = analyze_logs(logs)

    assert "errors" in result