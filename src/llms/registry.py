from llms.providers.groq_provider import GroqProvider
from llms.providers.huggingface_provider import HuggingFaceProvider



PROVIDERS = {
    'groq' : GroqProvider(),

    'hugging_face' : HuggingFaceProvider()
}