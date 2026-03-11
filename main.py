from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy.orm import Session
import models, schemas, crud, auth
from db import engine, get_db
from notes import router
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

templates = Jinja2Templates(directory="templates")


models.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(router)
# @app.get("/")
# def home():
#     return {"message": "Notes API running"}
@app.get("/", response_class=HTMLResponse)
async def read_login(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.get("/dashboard", response_class=HTMLResponse)
async def read_dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@app.post("/")
def create(user : schemas.UserCreate , db : Session=Depends(get_db)):
    return crud.createuser(db, user)
    
@app.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == form_data.username).first()
    
    if not user or not auth.verify(form_data.password, user.password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    # Generate the token string
    generated_token = auth.create_access_token(data={"sub": user.username})
    
    # FIX: Ensure "access_token" is a STRING (the key)
    # and generated_token is the VARIABLE (the value)
    return {"access_token": generated_token, "token_type": "bearer"}

