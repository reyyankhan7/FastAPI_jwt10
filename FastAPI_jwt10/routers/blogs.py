from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from database import get_db
from schemas import BlogPostOut, BlogPostCreate
from crud import create_blog_post, get_all_blog_posts, get_blog_post
from auth import get_current_user
from models import User

router = APIRouter(prefix="/blogs", tags=["blogs"])

@router.post("/", status_code=201, response_model=BlogPostOut)
def create_blog(blog: BlogPostCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return create_blog_post(db, blog, current_user.id, current_user.username)

@router.get("/", response_model=List[BlogPostOut])
def read_all_blogs(db: Session = Depends(get_db)):
    blogs = get_all_blog_posts(db)
    for b in blogs:
        b.author_username = b.author.username if b.author else None
        for c in b.comments:
            c.commenter_username = c.commenter.username if c.commenter else None
    return blogs

@router.get("/{post_id}", response_model=BlogPostOut)
def read_blog(post_id: int, db: Session = Depends(get_db)):
    blog = get_blog_post(db, post_id)
    if not blog:
        raise HTTPException(status_code=404, detail="Blog post not found")
    blog.author_username = blog.author.username if blog.author else None
    for c in blog.comments:
        c.commenter_username = c.commenter.username if c.commenter else None
    return blog