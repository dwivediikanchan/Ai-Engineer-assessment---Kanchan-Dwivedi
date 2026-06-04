def classify_query(question):

    q = question.lower()

    if "anomaly" in q:
        return "anomaly"

    if "count" in q or "how many" in q:
        return "aggregation"

    if "average" in q:
        return "analytics"

    return "general"