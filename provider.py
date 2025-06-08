# Learn more about building a Python provider: https://promptfoo.dev/docs/providers/python/
import json
import os
from typing import Dict, Any

import requests
from dotenv import load_dotenv
from loguru import logger

from llm_types import CompletionResponse, Message, ProviderResponse, RequestPayload, TokenUsage
from logger_service import init_logger

init_logger()


@logger.catch
def call_api(prompt: str, options: Dict[str, Any], context: Dict[str, Any]) -> ProviderResponse:
    config = options.get('config', {})

    if config is {}:
        raise Exception('Config must be provided')

    model = config.get('model', "")
    if model == "":
        raise Exception('Model must be provided')

    result = request_provider_response(prompt, config)

    return result


def request_provider_response(prompt: str, config: Dict[str, str]) -> ProviderResponse:
    load_dotenv()
    url = config.get('url', "https://inference.it.hs-heilbronn.de/api/chat/completions")

    new_payload = RequestPayload(messages=[Message(role="user", content=prompt)], **config)

    headers = {
        "Authorization": f"Bearer {os.getenv('HHN_API_KEY')}"
    }
    response = requests.post(url=url,
                             data=new_payload.model_dump_json(),
                             headers=headers)

    logger.info(f"Request: {new_payload.model_dump_json()}\tGot: {response.json()}")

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
