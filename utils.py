def calculate_score(results):
    passed = sum(results.values())
    total = len(results)

    return int((passed / total) * 100)


def security_status(score):

    if score >= 80:
        return "Secure"

    elif score >= 50:
        return "Moderately Secure"

    return "Needs Improvement"