from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud, schemas,auth, models
from db import get_db
from crud import get_user_notes

router = APIRouter(prefix="/notes")

@router.post("/", response_model=schemas.NoteResponse)
def create_note(
    note: schemas.NoteCreate, 
    db: Session = Depends(get_db), 
    current_user: schemas.UserResponse = Depends(auth.get_current_user)
):
    # current_user is now automatically populated by the JWT token
    return crud.createnote(db, note, current_user.id)

@router.get("/", response_model=list[schemas.NoteResponse])
def get_notes(
    db: Session = Depends(get_db), 
    current_user: schemas.UserResponse = Depends(auth.get_current_user)
):
    return db.query(models.Note).filter(models.Note.owner_id == current_user.id).all()