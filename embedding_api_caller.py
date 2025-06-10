from typing import Union, Dict, Any

import requests


def similarity_call(output: str, context) -> Union[bool, float, Dict[str, Any]]:
    config = context.get('config', {})

    response = None

    while response is None:
        response = requests.post(
            "http://127.0.0.1:8000/similarity",
            json={
                "output": output,
                "config": config
            }
        )

    return response.json()["similarity"]
