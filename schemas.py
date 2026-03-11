from pydantic import BaseModel

class UserCreate(BaseModel):
    username : str
    password : str

class NoteCreate(BaseModel):
    title : str
    content : str

class UserResponse(BaseModel):
    id : int
    username : str
    
    class Config:
        from_attributes=True

class Token(BaseModel):
    access_token : str
    token_type : str

class NoteResponse(BaseModel):
    id : int
    title : str 
    content : str 

    class Config:
        from_attributes=True

        