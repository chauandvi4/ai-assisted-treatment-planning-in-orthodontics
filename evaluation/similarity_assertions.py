import os
from typing import Union, Dict, Any

import requests
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity

from markdown_reader import split_markdown_by_headings


def calc_cosine_to_expected_output(output: str, context) -> Union[bool, float, Dict[str, Any]]:
    load_dotenv()

    output_embeddings = __request_embedding(output)

    ground_truth = context.get("vars").get("expectedOutput")
    ground_truth_embeddings = __request_embedding(ground_truth)

    similarity = __calculate_cosine_similarity(output_embeddings, ground_truth_embeddings)

    return similarity


def similarity_per_topic(output: str, context) -> Union[bool, float, Dict[str, Any]]:
    config = context.get('config')

    out = {
        'pass': True,
        'score': 0.0,
        'reason': '',
    }

    output_embeddings = __request_embedding(output)

    ground_truth = context.get("vars").get("inputPath")
    splitted_ground_truth = split_markdown_by_headings(ground_truth, heading_level=2)
    print(f"{splitted_ground_truth=}")
    scores = []

    for section in splitted_ground_truth:
        print(f"{section=}")
        section_embeddings = __request_embedding(f"{section['title']}\nf{"".join(section['content']).strip()}")

        section_similarity = __calculate_cosine_similarity(output_embeddings, section_embeddings)
        scores.append(section_similarity)
        out["reason"] = out.get("reason",
                                "") + f"Similarity with section '{section["title"]}' {section_similarity:.2f}\n"

    out["score"] = float(sum(scores) / len(scores))
    return out


def __request_embedding(input_value: str) -> list[float]:
    load_dotenv()

    request_body = {
        "model": f"{os.getenv("EMBEDDING_MODEL")}",
        "input": [
            str(input_value)
        ]
    }

    headers = {"Authorization": f"Bearer {str(os.getenv('LITELLM_API_KEY'))}"}

    response = requests.post(f"{os.getenv("LITELLM_BASE_URL")}v1/embeddings",
                             json=request_body,
                             headers=headers)

    response.raise_for_status()

    return response.json()["data"][0]["embedding"]


def __calculate_cosine_similarity(output_embeddings, ground_truth_embeddings):
    return cosine_similarity([output_embeddings],
                             [ground_truth_embeddings])[0][0]
