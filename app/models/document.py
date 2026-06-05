from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime
)

from datetime import datetime

from app.database.base import Base

class Document(Base):

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True)

    filename = Column(String(255))

    document_type = Column(String(50))

    status = Column(String(50))

    uploaded_by = Column(Integer)

    uploaded_at = Column(
        DateTime,
        default=datetime.utcnow
    )