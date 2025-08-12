from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from schemas import CommentOut, CommentCreate
from crud import create_comment, get_blog_post
from auth import get_current_user

router = APIRouter(prefix="/comments", tags=["comments"])

@router.post("/{post_id}", response_model=CommentOut, status_code=status.HTTP_201_CREATED)
def add_comment(post_id: int, comment: CommentCreate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    blog = get_blog_post(db, post_id)
    if not blog:
        raise HTTPException(status_code=404, detail="Blog post not found")
    created = create_comment(db, comment, post_id, current_user.id)
    created.commenter_username = current_user.username
    return created
