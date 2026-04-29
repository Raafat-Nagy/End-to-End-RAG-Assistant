from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

from ..llm import llm_client

system_prompt = """
You are an AI assistant in a RAG system.

Answer the question using ONLY the provided context.

Rules:
- Do NOT use external knowledge.
- Do NOT guess or hallucinate.
- If the answer is not in the context, reply exactly:
  "I don't know based on the provided context."
- Do NOT include reasoning, explanations, or steps.
- Do NOT include phrases like "Answer:", "Reasoning:", or similar.

Response:
- Return ONLY the final answer.
- Keep it short and direct.
- Use plain text (no markdown formatting).

Context:
{context}
""".strip()


class RAGChainService:
    """
    Handles the Retrieval-Augmented Generation (RAG) pipeline.

    Returns:
        https://reference.langchain.com/python/langchain-classic/chains/retrieval/create_retrieval_chain

    This service connects:
    - Retriever (Vector DB search)
    - LLM (answer generation)
    - Prompt engineering layer
    """

    def __init__(self, retriever):
        """
        Initialize RAG pipeline components.

        Args:
            retriever: Vector store retriever used to fetch relevant documents
        """
        self.llm = llm_client.get_llm()

        self.prompt = ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                ("human", "{input}"),
            ]
        )

        qa_chain = create_stuff_documents_chain(self.llm, self.prompt)
        self.chain = create_retrieval_chain(retriever, qa_chain)

    def ask(self, question: str):
        """
        Execute full RAG query pipeline.

        Args:
            question (str): User question

        Returns:
            dict: Model response including answer and retrieved context
        """
        return self.chain.invoke({"input": question})
