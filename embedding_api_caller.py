from typing import Union, Dict, Any

import requests


def jina_similarity_post(output: str, context) -> Union[bool, float, Dict[str, Any]]:
    config = context.get('config', {})

    response = requests.post(
        "http://127.0.0.1:8000/similarity",
        json={
            "output": output,
            "config": config
        }
    )

    return response.json()["passed"]
