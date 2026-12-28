import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:1.5b"
CONTEXT_WINDOW = 4096
MAX_OUTPUT_TOKENS = 100


def generate_response(prompt: str) -> str:
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "num_ctx": CONTEXT_WINDOW,
            "num_predict": MAX_OUTPUT_TOKENS,
        },
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=(3, 120))

        response.raise_for_status()

    except requests.exceptions.Timeout as e:
        raise RuntimeError("LLM request timed out") from e

    except requests.exceptions.ConnectionError as e:
        raise RuntimeError("LLM service unavailable") from e

    except requests.exceptions.HTTPError as e:
        raise RuntimeError("LLM returned an HTTP error") from e

    data = response.json()

    total_duration = data.get("total_duration", 0) / 1e9
    decode_duration = data.get("eval_duration", 0) / 1e9

    input_tokens = data.get("prompt_eval_count", 0)
    output_tokens = data.get("eval_count", 0)

    tps = output_tokens / decode_duration if decode_duration > 0 else 0

    print(f"Total latency: {total_duration:.2f} seconds")
    print(f"Input tokens: {input_tokens}")
    print(f"Output tokens: {output_tokens}")
    print(f"Throughput: {tps:.2f} tokens/sec")
    print(f"Stop reason: {data.get('done_reason')}")

    return data["response"]


if __name__ == "__main__":
    try:
        result = generate_response("Explain microservices in two sentences")
        print(result)

    except RuntimeError as e:
        print(f"Error: {e}")


def generate_chat_response(messages: list) -> str:
    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False,
        "options": {"num_predict": 100},
    }

    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json=payload,
            timeout=(3, 120),
        )

        response.raise_for_status()

        return response.json()["message"]["content"]

    except requests.exceptions.RequestException as e:
        raise RuntimeError("LLM chat request failed") from e
