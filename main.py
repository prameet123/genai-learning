import asyncio

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.llm import generate_response, MODEL_NAME
import time
from app.memory import get_history, save_conversation
from app.llm import generate_chat_response

app = FastAPI(title="GenAI Learning API")
llm_semaphore = asyncio.Semaphore(2)


class ChatRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=100)
    question: str = Field(min_length=3, max_length=500)


class QuestionRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)


class AnswerResponse(BaseModel):
    answer: str
    model: str


async def generate_answer(question: str) -> AnswerResponse:
    request_start = time.perf_counter()

    try:
        await asyncio.wait_for(llm_semaphore.acquire(), timeout=5.0)
    except asyncio.TimeoutError:
        raise HTTPException(
            status_code=503,
            detail="LLM server is busy. Please try again later.",
            headers={"Retry-After": "5"},
        )

    try:
        inference_start = time.perf_counter()
        queue_time = inference_start - request_start

        answer = await asyncio.to_thread(generate_response, question)

        inference_time = time.perf_counter() - inference_start

        print(f"Queue wait: {queue_time:.2f}s")
        print(f"LLM service time: {inference_time:.2f}s")

        return AnswerResponse(
            answer=answer,
            model=MODEL_NAME,
        )

    finally:
        llm_semaphore.release()


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/ask", response_model=AnswerResponse)
async def ask(request: QuestionRequest):
    try:
        return await generate_answer(request.question)

    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e)) from e


@app.post("/chat", response_model=AnswerResponse)
async def chat(request: ChatRequest):

    history = await asyncio.to_thread(get_history, request.session_id)

    history.append({"role": "user", "content": request.question})

    try:
        answer = await asyncio.to_thread(generate_chat_response, history)

    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e)) from e

    await asyncio.to_thread(
        save_conversation, request.session_id, request.question, answer
    )

    return AnswerResponse(answer=answer, model=MODEL_NAME)
