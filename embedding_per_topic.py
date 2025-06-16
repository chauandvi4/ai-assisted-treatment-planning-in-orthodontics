from typing import Union, Dict, Any

from embedding_api_caller import similarity_call
from markdown_reader import split_markdown_by_headings


def similarity_per_topic(output: str, context) -> Union[bool, float, Dict[str, Any]]:
    config = context.get('config')

    out = {
        'pass': True,
        'score': 0.0,
        'reason': '',
    }

    splitted_groundTruth = split_markdown_by_headings(config.get('groundTruthPath'), heading_level=2)
    print(f"{splitted_groundTruth=}")
    scores = []

    for section in splitted_groundTruth:
        print(f"{section=}")
        section_similarity = similarity_call(output, {
            "config": {"groundTruth": f"{section['title']}\nf{"".join(section['content']).strip()}"}})

        print(section_similarity)

        scores.append(section_similarity)
        out["reason"] = out.get("reason",
                                "") + f"Similarity with section '{section["title"]}' {section_similarity:.2f}\n"

    out["score"] = float(sum(scores) / len(scores))
    print(f"{out=}")
    return out
