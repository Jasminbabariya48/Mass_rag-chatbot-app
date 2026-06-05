from sqlalchemy import Column, Integer, String, DateTime

from app.database.base import Base
from sqlalchemy.orm import relationship

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True)
    
    description = Column(String(255))
    
    created_at = Column(DateTime)

    users = relationship("User", back_populates="role")