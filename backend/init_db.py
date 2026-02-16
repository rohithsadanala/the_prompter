from app.core.db import engine, Base
from app.models.prompt import Prompt

print("Creating tables in the database...")
Base.metadata.create_all(bind=engine)
print("Tables created successfully!")