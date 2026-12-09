from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.documents import Document

def get_document(db: Session, document_id: int, user_id: int):
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    if document.user_id != user_id:
        raise HTTPException(
            status_code=403,
            detail="You do not have permission to access this document"
        )
    return document