# Learn more about building a Python provider: https://promptfoo.dev/docs/providers/python/
from typing import Dict, Any

from llm_types import ProviderResponse
from provider import request_provider_response


def call_api(prompt: str, options: Dict[str, Any], context: Dict[str, Any]) -> ProviderResponse:
    config = options.get('config', {})

    result = request_provider_response(prompt, "llama3:latest", config)

    return result
