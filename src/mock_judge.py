"""
模拟LLM Judge

实际项目可以替换为:
GPT-4
Claude
Qwen
DeepSeek
"""


def judge(case):

    reply = case["auto_reply"]

    score = {
        "accuracy": 8,
        "helpfulness": 8,
        "tone": 8,
        "hallucination": 10
    }


    # 主动解决问题能力

    weak_words = [
        "建议查看",
        "联系客服",
        "自行",
        "详情页"
    ]


    for w in weak_words:

        if w in reply:

            score["helpfulness"] -= 1



    # 判断是否只是流程，没有解决问题

    if "订单号" not in reply:

        if "退款" in case["user_question"]:
            score["helpfulness"] -= 2



    # 情绪场景

    emotion_words = [
        "抱歉",
        "不好意思",
        "理解"
    ]

    if any(
        x in reply
        for x in emotion_words
    ):
        score["tone"] += 1



    # 防止超过10

    for k in score:
        score[k] = min(
            max(score[k],0),
           10
        )


    score["reason"] = (
        "Mock规则评估，"
        "实际环境替换为LLM Judge"
    )


    return score