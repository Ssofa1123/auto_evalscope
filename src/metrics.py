"""
评估指标定义
"""


WEIGHTS = {
    "accuracy": 0.3,
    "helpfulness": 0.4,
    "tone": 0.2,
    "hallucination": 0.1
}


def calculate_total_score(scores):

    total = (
        scores["accuracy"] * WEIGHTS["accuracy"]
        +
        scores["helpfulness"] * WEIGHTS["helpfulness"]
        +
        scores["tone"] * WEIGHTS["tone"]
        +
        scores["hallucination"] * WEIGHTS["hallucination"]
    )

    return round(total, 2)