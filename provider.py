# Learn more about building a Python provider: https://promptfoo.dev/docs/providers/python/
import os

import requests
from dotenv import load_dotenv

from llm_types import CompletionResponse


def call_api(prompt, options, context):
    load_dotenv()

    config = options.get('config', None)
    llm_model = config.get('model', None)

    payload = {
        "model": llm_model,
        "messages": [
            {
                "role": "user", "content": prompt}
        ]
    }

    headers = {
        "Authorization": f"Bearer {os.getenv('HHN_API_KEY')}"
    }
    response = requests.post("https://inference.it.hs-heilbronn.de/api/chat/completions", json=payload,
                             headers=headers)

    completion = CompletionResponse(**response.json())

    # The result should be a dictionary with at least an 'output' field.
    result = {
        "output": completion.choices[0].message.content,
    }

    return result
