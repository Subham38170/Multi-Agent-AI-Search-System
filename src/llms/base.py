from abc import ABC,abstractmethod

class BaseLLMProvider(ABC):


    @abstractmethod
    def get_llm(
        self,
        model: str,
        temperature: float = 0
    ):
        pass