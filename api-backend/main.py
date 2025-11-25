# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from sqlalchemy import create_engine, text
# import os

# app = FastAPI()

# # CORS configuration
# origins = [
#     "http://localhost:5173",
#     "http://127.0.0.1:5173",
# ]

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # Database connection
# DATABASE_URL = os.getenv("DATABASE_URL", "mysql+pymysql://appuser:apppass@db:3306/appdb")
# engine = create_engine(DATABASE_URL)

# @app.get("/health")
# def health_check():
#     return {"status": "ok"}

# @app.get("/items")
# def read_items():
#     try:
#         with engine.connect() as connection:
#             result = connection.execute(text("SELECT 1"))
#             return {"message": "Database connected", "items": ["item1", "item2"]}
#     except Exception as e:
#         return {"error": str(e)}


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# from app.api.routes import auth, items
# from app.db.database import engine
from db.models import Base
from db.database import engine

app = FastAPI()

# CORS
origins = ["http://localhost:8001", "http://127.0.0.1:8001"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Crear tablas al iniciar (útil para el arranque inicial; luego usa Alembic)
@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

# Routers
# app.include_router(auth.router, prefix="/auth", tags=["auth"])
# app.include_router(items.router, prefix="/items", tags=["items"])
@app.get("/")
def read_root():
    return {"Hello": "World"}