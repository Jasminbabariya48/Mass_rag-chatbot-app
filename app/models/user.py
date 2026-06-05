from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime
)

from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.base import Base

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    username = Column(String(100), unique=True)

    email = Column(String(200), unique=True)

    password_hash = Column(String(255))

    role_id = Column(Integer,
                     ForeignKey("roles.id"))

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    role = relationship("Role",back_populates="users")