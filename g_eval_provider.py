# Learn more about building a Python provider: https://promptfoo.dev/docs/providers/python/
from typing import Dict, Any

from loguru import logger

from llm_types import ProviderResponse
from provider import request_provider_response


@logger.catch
def call_api(prompt: str, options: Dict[str, Any], context: Dict[str, Any]) -> ProviderResponse:
    config = options.get('config', {})
    config["model"] = "deepseek-v2:latest"

    result = request_provider_response(prompt, config)

    return result
