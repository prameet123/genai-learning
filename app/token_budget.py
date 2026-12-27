import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")

CONTEXT_WINDOW = 8000
MAX_OUTPUT_TOKENS = 2000
SAFETY_BUFFER = 500

def validate_token_budget(text: str):
    input_tokens = len(encoding.encode(text))

    max_input_tokens = (
        CONTEXT_WINDOW
        - MAX_OUTPUT_TOKENS
        - SAFETY_BUFFER
    )

    return {
        "input_tokens": input_tokens,
        "max_input_tokens": max_input_tokens,
        "is_valid": input_tokens <= max_input_tokens
    }


text = "What is the capital of India?"

print(validate_token_budget(text))