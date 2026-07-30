from dataclasses import dataclass


@dataclass
class LLMConfig:
    provider: str

    model: str

    temperature: float = 0

    max_tokens: int = 4000