from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))

class DocumentResponse(BaseModel):
    id: int
    title: str
    user_id: int