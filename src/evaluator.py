import json

from mock_judge import judge
from metrics import calculate_total_score



def load_json(path):

    with open(
        path,
        encoding="utf-8"
    ) as f:

        return json.load(f)



def evaluate(data):

    results=[]


    for case in data:

        scores = judge(case)


        total = calculate_total_score(
            scores
        )


        results.append({

            "id":
                case["id"],

            "question":
                case["user_question"],

            "reply":
                case["auto_reply"],

            "scores":
                scores,

            "total":
                total
        })


    return results