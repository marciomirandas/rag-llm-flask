from .models import Chunk
from core.extensions import db


class ChunkRepository:

    @staticmethod
    def create(data):
        chunk = Chunk(**data)

        db.session.add(chunk)
        db.session.commit()

        return chunk
