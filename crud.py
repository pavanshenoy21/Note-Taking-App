from sqlalchemy.orm import Session
import models,schemas
from auth import hash_password

def createuser(db : Session, user : schemas.UserCreate):
    hashed= hash_password(user.password)
    db_user= models.User(username= user.username,password=hashed)

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user

def createnote(db :  Session, user : schemas.NoteCreate, user_id : int):
    note = models.Note(title=user.title, content=user.content, owner_id= user_id)

    db.add(note)
    db.commit()
    db.refresh(note)
    return note

def get_user_notes(db :Session, user_id : int):
    return db.query(models.Note).filter(models.Note.owner_id==user_id).all()






