from openai import OpenAI

from app.config import (
    get_gemini_api_key,
    get_gemini_base_url,
    get_gemini_model,
    get_model_provider,
)


def get_client_and_model() -> tuple[OpenAI, str]:
    """Create and return the configured OpenAI-compatible client and model name."""
    provider = get_model_provider()

    if provider == "gemini":
        client = OpenAI(
            api_key=get_gemini_api_key(),
            base_url=get_gemini_base_url(),
        )
        model = get_gemini_model()
        return client, model

    raise ValueError(f"Unsupported model provider: {provider}")


def call_llm(prompt: str) -> str:
    """Send a prompt to the configured LLM and return its text response."""
    provider = get_model_provider()
    client, model = get_client_and_model()

    print(f"Using {provider}")
    print(f"Model: {model}")

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI research assistant.",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )

    if response.usage:
        print("\n=== Token Usage ===")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Completion tokens: {response.usage.completion_tokens}")
        print(f"Total tokens: {response.usage.total_tokens}")

    return response.choices[0].message.content or ""
