from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.router import router as prompt_router
from app.services.llm_engine import llm_engine
from app.models.prompt import Prompt

router = APIRouter()

@router.get("/")
def test():
    return {"message": "Chat works"}


@router.post("/optimize", response_model=ChatResponse)
async def optimize_prompt(request: ChatRequest, db: Session = Depends(get_db)):
    try:
        # 1. Analyze Complexity (Simple vs Complex)
        complexity = prompt_router.analyze_complexity(request.prompt)

        # 2. Call the AI Engine
        ai_response = llm_engine.process_prompt(request.prompt, complexity)

        # 3. Save to Database
        db_prompt = Prompt(
            original_text=request.prompt,
            refined_text=ai_response["refined_text"],
            complexity=complexity,
            model_used=ai_response["model_used"]
        )
        db.add(db_prompt)
        db.commit()
        db.refresh(db_prompt)

        # 4. Return Response
        return ChatResponse(
            original_prompt=request.prompt,
            refined_prompt=ai_response["refined_text"],
            model_used=ai_response["model_used"],
            complexity_score=complexity,
            tips="Try adding specific constraints for better results."
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))