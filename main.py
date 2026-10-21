
import asyncio

from fastapi import FastAPI
from pydantic import BaseModel, Field


app = FastAPI(title="GenAI Learning API")


class QuestionRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)


class AnswerResponse(BaseModel):
    answer: str
    model: str
    confidence: float = Field(ge=0, le=1)


async def generate_answer(question: str) -> AnswerResponse:
    # Simulate waiting for an external LLM API.
    await asyncio.sleep(1)

    return AnswerResponse(
        answer=f"This is a simulated answer to: {question}",
        model="fake-llm-v1",
        confidence=0.95,
    )


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/ask", response_model=AnswerResponse)
async def ask(request: QuestionRequest):
    answer = await generate_answer(request.question)
    return answer
