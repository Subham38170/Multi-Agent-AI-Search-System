from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from base import BaseLLMProvider
from config.settings import settings

class HuggingFaceProvider(BaseLLMProvider):
    def get_llm(self, model: str, temperature: float = 0):

        endpoint= HuggingFaceEndpoint(
            repo_id=model,
            temperature=temperature,
            huggingfacehub_api_token=settings.HF_TOKEN.get_secret_value()
        )
        return ChatHuggingFace(
            llm = endpoint
        )