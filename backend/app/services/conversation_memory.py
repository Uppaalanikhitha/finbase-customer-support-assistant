from uuid import uuid4
from threading import Lock

conversations = {}
MAX_HISTORY = 10
lock = Lock()


def create_conversation():

    conversation_id = str(uuid4())

    with lock:
        conversations[conversation_id] = []

    return conversation_id


def get_history(conversation_id):

    with lock:
        return [
            message.copy()
            for message in conversations.get(conversation_id, [])
        ]


def add_message(conversation_id, question, answer):

    with lock:

        if conversation_id not in conversations:
            conversations[conversation_id] = []

        conversations[conversation_id].append({
            "question": question,
            "answer": answer
        })

        conversations[conversation_id] = (
            conversations[conversation_id][-MAX_HISTORY:]
        )


def clear_conversation(conversation_id):

    with lock:
        conversations.pop(conversation_id, None)