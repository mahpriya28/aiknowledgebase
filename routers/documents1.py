from services.document_service import get_document
from models.documents import DocumentResponse
from dependencies.database import DbSession
from dependencies.authentication import CurrentUser

@router.get("/{document_id}", response_model=DocumentResponse)
def read_document(
    document_id: int,
    db: DbSession,
    current_user: CurrentUser
):
    return get_document(
        db=db,
        document_id=document_id,
        user_id=current_user.id
    )