from typing import Union, Dict, Any

import requests
from loguru import logger
from sentence_transformers import SentenceTransformer


def ling_similarity_post(output: str, context) -> Union[bool, float, Dict[str, Any]]:
    config = context.get('config', {})

    response = requests.post(
        "http://127.0.0.1:8000/similarity",
        json={
            "output": output,
            "config": config
        }
    )

    return response.json()["passed"]


def ling_similarity(output: str, context) -> Union[bool, float, Dict[str, Any]]:
    config: dict[str, str] = context.get('config', {})

    if config == {}:
        raise Exception('No config provided')

    required_parameters = ["groundTruth"]

    threshold: float = config.get("threshold", 0.6)  # default to 0.6
    ground_truth: str = config.get("groundTruth", None)

    if ground_truth.startswith("file://"):
        file_name = ground_truth[len("file://"):]

        with open(file_name, "r", encoding="utf-8") as f:
            ground_truth: str = f.read()

    model = SentenceTransformer("Linq-AI-Research/Linq-Embed-Mistral")

    logger.info(f"Comparing:\n{output=}\nwith\n{ground_truth=}")

    output_embeddings = model.encode(output)
    ground_truth_embeddings = model.encode(ground_truth)

    similarity = model.similarity(output_embeddings, ground_truth_embeddings)

    return similarity.tolist()[0][0]
