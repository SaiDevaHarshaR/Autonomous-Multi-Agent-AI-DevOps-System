def calculate_confidence(history):
    score = 0

    for step in history:
        if "error" in str(step).lower():
            score += 0.2
        else:
            score += 0.4

    return min(score, 1.0)