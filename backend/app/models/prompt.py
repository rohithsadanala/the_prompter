from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.sql import func
from app.core.db import Base


class Prompt(Base):
    __tablename__ = "prompts"

    id = Column(Integer, primary_key=True, index=True)

    original_text = Column(Text, nullable=False)

    refined_text = Column(Text, nullable=True)

    model_used = Column(String, default="unknown")

    complexity = Column(String, default="simple")

    meta_data = Column(JSON, default={})

    created_at = Column(DateTime(timezone=True), server_default=func.now())