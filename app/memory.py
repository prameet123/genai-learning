conversations = {}


def get_history(session_id: str) -> list:
    return conversations.get(session_id, []).copy()


def add_message(session_id: str, role: str, content: str):
    if session_id not in conversations:
        conversations[session_id] = []

    conversations[session_id].append({"role": role, "content": content})
