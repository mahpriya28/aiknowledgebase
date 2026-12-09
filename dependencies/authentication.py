from typing import Annotated
from fastapi import Depends, HTTPException
from sqlalchemy.orm import User

def get_current_user():
    user = validate_token_and_get_user()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )

    return user

CurrentUser = Annotated[User, Depends(get_current_user)]
