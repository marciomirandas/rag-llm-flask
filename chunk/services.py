from langchain_chroma import Chroma
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from .repositories import ChunkRepository


PROMPT_TEMPLATE = """
Responda a pergunta do usuário:
{question}
com base nessas informações abaixo:
{text}
"""

MIN_RELEVANCE_SCORE = 0.7


class RetrievalService:
    def __init__(self, db: Chroma, model: ChatOpenAI):
        self.db = db
        self.model = model
        self.prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)

    def search(self, question: str) -> str | None:
        results = self.db.similarity_search_with_relevance_scores(question, k=1)
        if not results or results[0][1] < MIN_RELEVANCE_SCORE:
            return None
        text = results[0][0].page_content
        prompt = self.prompt.invoke({"question": question, "text": text})
        return self.model.invoke(prompt).content


class VectorStoreService:
    def __init__(self, db: Chroma):
        self.db = db

    def add_chunk(self, chunk) -> None:
        self.db.add_texts(
            texts=[chunk.text],
            metadatas=[{"chunk_id": chunk.id, "user_id": chunk.user_id}],
            ids=[str(chunk.id)]
        )


class ChunkService:
    def __init__(self, repo: ChunkRepository, vector_store: VectorStoreService):
        self.repo = repo
        self.vector_store = vector_store

    def create_chunk(self, data: dict):
        chunk = self.repo.create(data)
        self.vector_store.add_chunk(chunk)
        return chunk
