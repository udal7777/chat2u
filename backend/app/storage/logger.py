import json
from datetime import datetime
import os

class ConversationLogger:
    def __init__(self):
        log_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "logs"))
        os.makedirs(log_dir, exist_ok=True)
        self.log_file = os.path.join(log_dir, "conversations.log")

    def log_message(self, session_id, role, text, meta=None):
        doc = {
            "session_id": session_id,
            "role": role,
            "text": text,
            "meta": meta or {},
            "ts": datetime.utcnow().isoformat()
        }
        with open(self.log_file, "a") as f:
            f.write(json.dumps(doc) + "\n")
