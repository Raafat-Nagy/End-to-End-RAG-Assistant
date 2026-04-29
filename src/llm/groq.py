from langchain_groq import ChatGroq

from ..config import settings


class GroqLLM:
    def get_llm(self, temperature: float = 0.5):
        """
        Create and return a configured Groq chat model instance.

        Args:
            temperature (float): Controls randomness in model output. Lower values = more deterministic | higher values = more creative.

        Returns:
            ChatGroq: Initialized LLM instance ready for inference.
        """
        return ChatGroq(
            model=settings.GROQ_MODEL,
            api_key=settings.GROQ_API_KEY,
            temperature=temperature,
        )
