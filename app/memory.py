from app.db import get_connection


def get_history(session_id: str) -> list:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT role, content
                FROM chat_messages
                WHERE session_id = %s
                ORDER BY id ASC
                """,
                (session_id,),
            )

            return [
                {"role": role, "content": content} for role, content in cur.fetchall()
            ]


def save_conversation(
    session_id: str,
    question: str,
    answer: str,
):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO chat_sessions (session_id)
                VALUES (%s)
                ON CONFLICT (session_id)
                DO UPDATE SET updated_at = NOW()
                """,
                (session_id,),
            )

            cur.executemany(
                """
                INSERT INTO chat_messages
                (session_id, role, content)
                VALUES (%s, %s, %s)
                """,
                [
                    (session_id, "user", question),
                    (session_id, "assistant", answer),
                ],
            )
