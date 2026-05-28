from functools import lru_cache
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma
from .services import RetrievalService, VectorStoreService, ChunkService
from .repositories import ChunkRepository


PERSIST_DIRECTORY = "db"


@lru_cache(maxsize=1)
def get_embeddings() -> OpenAIEmbeddings:
    return OpenAIEmbeddings()


@lru_cache(maxsize=1)
def get_model() -> ChatOpenAI:
    return ChatOpenAI(model="gpt-4o-mini")


@lru_cache(maxsize=1)
def get_vector_db() -> Chroma:
    return Chroma(
        persist_directory=PERSIST_DIRECTORY,
        embedding_function=get_embeddings()
    )


def make_retrieval_service() -> RetrievalService:
    return RetrievalService(db=get_vector_db(), model=get_model())


def make_chunk_service() -> ChunkService:
    return ChunkService(
        repo=ChunkRepository(),
        vector_store=VectorStoreService(db=get_vector_db())
    )
