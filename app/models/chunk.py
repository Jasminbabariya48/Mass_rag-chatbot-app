from sqlalchemy import (
    Column,
    Integer,
    Text,
    ForeignKey
)

from app.database.base import Base

class Chunk(Base):

    __tablename__ = "chunks"

    id = Column(Integer, primary_key=True)

    document_id = Column(
        Integer,
        ForeignKey("documents.id")
    )

    chunk_index = Column(Integer)

    chunk_text = Column(Text)

    vector_id = Column(Text)