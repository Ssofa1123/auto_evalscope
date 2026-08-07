import os
from pathlib import Path


from evaluator import (
    load_json,
    evaluate
)

from report import (
    generate_report,
    save_json,
    save_markdown
)

BASE_DIR = Path(__file__).resolve().parent.parent

def main():

    data_path = (
        BASE_DIR 
        / "data"
        / "auto_replies.json"
    )

    data = load_json(
        data_path
    )


    results=evaluate(
        data
    )


    report=generate_report(
        results
    )

    output_dir = BASE_DIR / "output"

    output_dir.mkdir(
        exist_ok=True
    )


    save_json(
        results,
        output_dir / "evaluation_report.json"
    )


    save_markdown(
        report,
        output_dir / "evaluation_report.md"
    )


    print(
        "评估完成"
    )


    print(report)



if __name__=="__main__":

    main()