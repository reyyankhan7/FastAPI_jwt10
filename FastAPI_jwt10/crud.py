from sqlalchemy.orm import Session
from models import User, BlogPost, Comment
from schemas import UserCreate, BlogPostCreate, CommentCreate
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str):
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)

def create_user(db: Session, user: UserCreate):
    hashed = get_password_hash(user.password)
    db_user = User(username=user.username, hashed_password=hashed)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

def authenticate_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)
    if not user or not verify_password(password, user.hashed_password):
        return False
    return user
def create_blog_post(db: Session, blog: BlogPostCreate, user_id: int, author_username: str):
    db_blog = BlogPost(
        title=blog.title,
        content=blog.content,
        author_id=user_id,
        author_username=author_username
    )
    db.add(db_blog)
    db.commit()
    db.refresh(db_blog)
    return db_blog

def get_blog_post(db: Session, post_id: int):
    return db.query(BlogPost).filter(BlogPost.id == post_id).first()

def get_all_blog_posts(db: Session):
    return db.query(BlogPost).order_by(BlogPost.created_at.desc()).all()

def get_blog_posts_by_user(db: Session, user_id: int):
    return db.query(BlogPost).filter(BlogPost.author_id == user_id).all()

def create_comment(db: Session, comment: CommentCreate, post_id: int, user_id: int):
    db_comment = Comment(content=comment.content, post_id=post_id, commenter_id=user_id)
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment

def get_comments_by_post(db: Session, post_id: int):
    return db.query(Comment).filter(Comment.post_id == post_id).order_by(Comment.created_at.asc()).all()
