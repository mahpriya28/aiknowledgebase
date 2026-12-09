# from fastapi import APIRouter

# router = APIRouter(
#     prefix="/api/documents",
#     tags=["Documents"]
# )

# router.get("/")
# def get_documents():
#     return {"message": "Documents retrieved successfully"}

from xml.dom.minidom import Document

from fastapi import APIRouter, HTTPException, Depends
from typing import Annotated
from sqlalchemy.orm import Session

from models import User, documents
from schemas import DocumentResponse
from database import SessionLocal

router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user():
    user = validate_token_and_get_user()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )

    return user

DbSession = Annotated[Session, Depends(get_db)]
CurrentUser = Annotated[User, Depends(get_current_user)]


@router.get("/{document_id}", response_model=DocumentResponse)
def get_document(
    document_id: int,
    db: DbSession,
    current_user: CurrentUser
):
    # Your implementation here
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
            raise HTTPException(status_code=404, detail="Document not found")

    if document.user_id != current_user.id:
        raise HTTPException(status_code=403, detail=f"User {current_user.id} cannot access the document {document_id}")
    
    return document