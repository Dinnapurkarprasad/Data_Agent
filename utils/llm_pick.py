import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


def pick_llm(model_level: str) -> ChatOpenAI:
    if model_level.lower() == "low":
        model = "nvidia/nemotron-3.5-lightning:free"

    elif model_level.lower() == "medium":
        model = "openrouter/free"

    elif model_level.lower() == "high":
        model = "openrouter/free"

    else:
        raise ValueError(
            f"Invalid model level: {model_level}. "
            "Expected: low, medium, or high."
        )

    return ChatOpenAI(
        model=model,
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY"),
    )

