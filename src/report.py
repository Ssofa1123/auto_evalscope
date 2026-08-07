import json



def generate_report(results):


    avg = round(
        sum(
            x["total"]
            for x in results
        )
        /
        len(results),
        2
    )


    worst = sorted(
        results,
        key=lambda x:x["total"]
    )[:3]


    report={

        "sample_count":
            len(results),

        "average_score":
            avg,

        "worst_cases":
            [
                {
                    "id":
                    x["id"],

                    "score":
                    x["total"],

                    "question":
                    x["question"]

                }

                for x in worst
            ]
    }


    return report



def save_json(data,path):

    with open(
        path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            ensure_ascii=False,
            indent=2
        )



def save_markdown(report,path):

    text=f"""

# 自动回复质量评估报告


## 总体结果


样本数量:

{report["sample_count"]}


平均分:

{report["average_score"]}/10



## 最差Case


"""


    for c in report["worst_cases"]:

        text += f"""

### {c["id"]}

问题:

{c["question"]}


得分:

{c["score"]}


"""


    with open(
        path,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(text)