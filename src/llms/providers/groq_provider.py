from langchain_groq import ChatGroq
from base import BaseLLMProvider
from config.settings import settings


class GroqProvider(BaseLLMProvider):
    def get_llm(
        self,
        model,
        temperature = 0
    ):
        return ChatGroq(
            model = model,
            temperature=temperature,
            api_key=settings.GROQ_API_KEY.get_secret_value()
        )