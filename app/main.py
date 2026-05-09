# app/main.py
from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from . import auth, schemas

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@app.post("/register")
def register(user: schemas.UserCreate):
    # Hash Password
    hashed = auth.hash_password(user.password)
    return {"message": f"User {user.username} created successfully"}

@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # Create Token
    access_token = auth.create_access_token(data={"sub": form_data.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/users/me")
def get_me(token: str = Depends(oauth2_scheme)):
    return {"username": "current_user", "info": "This is protected data!"}