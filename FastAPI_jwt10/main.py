from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
from database import engine, Base, get_db
from crud import authenticate_user, create_user
from auth import create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES, get_current_user
from routers import blogs, comments
from schemas import UserCreate, UserOut

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI JWT Blog with Comments")

app.include_router(blogs.router)
app.include_router(comments.router)

@app.post("/register", response_model=UserOut)
def register(user: UserCreate, db=Depends(get_db)):
    return create_user(db, user)

@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db=Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/me", response_model=UserOut)
def read_current_user(current_user = Depends(get_current_user)):
    return current_user
