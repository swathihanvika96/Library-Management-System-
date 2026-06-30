from fastapi import FastAPI

from app.database import Base, engine

# Import all models so SQLAlchemy creates the tables
from app.models.user import User
from app.models.book import Book
from app.models.member import Member
from app.models.issue import Issue

# Import routers
from app.routes.auth import router as auth_router
from app.routes.books import router as books_router
from app.routes.members import router as members_router
from app.routes.issues import router as issues_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library Management System",
    version="1.0.0",
    description="Library Management System using FastAPI with JWT Authentication"
)

# Include routers
app.include_router(auth_router)
app.include_router(books_router)
app.include_router(members_router)
app.include_router(issues_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Library Management System API",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {
        "status": "OK"
    }