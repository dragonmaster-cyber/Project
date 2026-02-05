def score_source(source):
    score = 0.5
    if ".edu" in source["url"] or ".org" in source["url"]:
        score += 0.3
    if "202" in source["content"]:
        score += 0.2
    return min(score, 1.0)
