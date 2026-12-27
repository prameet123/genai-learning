import requests
import time
from concurrent.futures import ThreadPoolExecutor

URL = "http://localhost:8000/ask"


def send_request(request_id):
    start = time.perf_counter()

    response = requests.post(
        URL,
        json={
            "question": "Explain microservices in one sentence"
        },
        timeout=180
    )

    duration = time.perf_counter() - start

    print(
        f"Request {request_id}: "
        f"Status={response.status_code}, "
        f"Latency={duration:.2f}s"
    )


if __name__ == "__main__":
    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=5) as executor:
        list(executor.map(send_request, range(1, 6)))

    print(
        f"Total execution: "
        f"{time.perf_counter() - start:.2f}s"
    )