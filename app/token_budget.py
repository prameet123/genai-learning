import tiktoken

from app.config import (
    CONTEXT_WINDOW,
    MAX_OUTPUT_TOKENS,
    SAFETY_BUFFER,
)

encoding = tiktoken.get_encoding("cl100k_base")


def count_tokens(text: str) -> int:
    return len(encoding.encode(text))


def calculate_document_budget(question: str, instructions: str) -> int:

    question_tokens = count_tokens(question)
    instruction_tokens = count_tokens(instructions)

    available_tokens = (
        CONTEXT_WINDOW
        - MAX_OUTPUT_TOKENS
        - SAFETY_BUFFER
        - question_tokens
        - instruction_tokens
    )

    return max(0, available_tokens)


if __name__ == "__main__":
    budget = calculate_document_budget(
        question="How can I reset my password?",
        instructions="Answer using only the provided context.",
    )

    print("Available document tokens:", budget)
