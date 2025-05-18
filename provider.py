# Learn more about building a Python provider: https://promptfoo.dev/docs/providers/python/
import os
from typing import Dict, Any

import requests
from dotenv import load_dotenv

from llm_types import CompletionResponse, Message, ProviderResponse, RequestPayload, TokenUsage


def call_api(prompt: str, options: Dict[str, Any], context: Dict[str, Any]) -> ProviderResponse:
    load_dotenv()
    config = options.get('config', None)

    if config is None:
        raise Exception('Config must be provided')

    llm_model = config.get('model', None)

    if llm_model is None:
        raise Exception('Model must be provided')

    new_payload = RequestPayload(model=llm_model, messages=[Message(role="user", content=prompt)])

    headers = {
        "Authorization": f"Bearer {os.getenv('HHN_API_KEY')}"
    }

    response = requests.post("https://inference.it.hs-heilbronn.de/api/chat/completions",
                             data=new_payload.model_dump_json(),
                             headers=headers)

    if response.status_code != 200:
        raise Exception(f"Received http response with code {response.status_code}:\n", response.json())

    completion = CompletionResponse(**response.json())

    result = ProviderResponse(output=completion.choices[0].message.content, error=None,
                              tokenUsage=TokenUsage(total=completion.usage.total_tokens,
                                                    prompt=completion.usage.prompt_tokens,
                                                    completion=completion.usage.completion_tokens), cost=None,
                              cached=None, logProbs=completion.choices[0].logprobs)

    return result
