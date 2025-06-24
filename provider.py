# Learn more about building a Python provider: https://promptfoo.dev/docs/providers/python/
import os
from typing import Dict, Any

import requests
from dotenv import load_dotenv
from loguru import logger

from llm_types import CompletionResponse, Message, ProviderResponse, RequestPayload, TokenUsage
from logger_service import init_logger

from requests.adapters import HTTPAdapter, Retry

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
    print(f"Request URL: {url}")
    new_payload = RequestPayload(messages=[Message(role="system", content="Alle Antworten müssen auf Deutsch verfasst werden."), Message(role="user", content=prompt)], **config)

    headers = {
        "Authorization": f"Bearer {os.getenv('HHN_API_KEY')}"
    }

    s = requests.Session()

    retries = Retry(total=50,
                    backoff_factor=1)

    s.mount('https://', HTTPAdapter(max_retries=retries))

    response = s.post(url=url,
                             data=new_payload.model_dump_json(),
                             headers=headers)

    logger.info(f"Request: {new_payload.model_dump_json()}\tGot: {response.json()}")

    completion = CompletionResponse(**response.json())
    logger.info(f"Completion: {completion}")

    return ProviderResponse(output=completion.choices[0].message.content, error=None,
                            tokenUsage=TokenUsage(total=completion.usage.total_tokens,
                                                  prompt=completion.usage.prompt_tokens,
                                                  completion=completion.usage.completion_tokens), cost=None,
                            cached=None, logProbs=completion.choices[0].logprobs)
