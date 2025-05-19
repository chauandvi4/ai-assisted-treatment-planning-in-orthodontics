# Learn more about building a Python provider: https://promptfoo.dev/docs/providers/python/
import json
import os
from typing import Dict, Any

import requests
from dotenv import load_dotenv

from llm_types import CompletionResponse, Message, ProviderResponse, RequestPayload, TokenUsage


def call_api(prompt: str, options: Dict[str, Any], context: Dict[str, Any]) -> ProviderResponse:
    config = options.get('config', {})

    if config is {}:
        raise Exception('Config must be provided')

    llm_model = config.get('model', "")

    if llm_model == "":
        raise Exception('Model must be provided')

    result = request_provider_response(prompt, llm_model, config)

    return result


def request_provider_response(prompt: str, llm_model: str, config: Dict[str, str]) -> ProviderResponse:
    url = config.get('url', "https://inference.it.hs-heilbronn.de/api/chat/completions")

    new_payload = RequestPayload(model=llm_model, messages=[Message(role="user", content=prompt)])

    load_dotenv()
    headers = {
        "Authorization": f"Bearer {os.getenv('HHN_API_KEY')}"
    }
    response = requests.post(url=url,
                             data=new_payload.model_dump_json(),
                             headers=headers)

    try:
        response.json()
        response.raise_for_status()
    except json.decoder.JSONDecodeError:
        raise Exception('Request failed: Are you connected to the HHN - Network?')
    except requests.exceptions.HTTPError as e:
        return ProviderResponse(output=None, error=response.json(),
                                tokenUsage=TokenUsage(total=0, prompt=0, completion=0), cost=None, cached=None,
                                logProbs=None)

    completion = CompletionResponse(**response.json())

    return ProviderResponse(output=completion.choices[0].message.content, error=None,
                            tokenUsage=TokenUsage(total=completion.usage.total_tokens,
                                                  prompt=completion.usage.prompt_tokens,
                                                  completion=completion.usage.completion_tokens), cost=None,
                            cached=None, logProbs=completion.choices[0].logprobs)
