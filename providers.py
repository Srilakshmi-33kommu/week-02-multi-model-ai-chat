"""Provider boundary and normalized text responses. No network calls are made."""
import os

class ProviderError(Exception):
    """Expected, user-displayable provider/configuration error."""

class MockProvider:
    def validate_config(self):
        return True

    def send(self, prompt):
        if prompt == "__RAISE__":
            raise ProviderError("Simulated provider failure.")
        if prompt == "__EMPTY__":
            return ""
        return f"Mock response: {prompt}"

class OpenAIProvider:
    def validate_config(self):
        # Inspect local configuration before any potential network request.
        if not os.getenv("OPENAI_API_KEY"):
            raise ProviderError("OPENAI_API_KEY is missing. Set it locally before using OpenAI.")
        return True

    def send(self, prompt):
        raise ProviderError("OpenAI network integration is intentionally not enabled in this offline lab.")

class GeminiProvider:
    def validate_config(self):
        if not os.getenv("GEMINI_API_KEY"):
            raise ProviderError("GEMINI_API_KEY is missing. Set it locally before using Gemini.")
        return True

    def send(self, prompt):
        raise ProviderError("Gemini network integration is intentionally not enabled in this offline lab.")

def normalize_response(response):
    """Normalize provider output to a safe string."""
    if response is None:
        return ""
    if not isinstance(response, str):
        return str(response)
    return response.strip()

def get_provider(name):
    providers = {
        "mock": MockProvider,
        "openai": OpenAIProvider,
        "gemini": GeminiProvider,
    }
    if name not in providers:
        raise ProviderError(f"Unknown provider '{name}'. Choose mock, openai, or gemini.")
    return providers[name]()
