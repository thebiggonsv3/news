import json
import os
import urllib.request
from dotenv import load_dotenv

load_dotenv()

class Connection:
    def __init__(self):
        host = os.environ["TURSO_DATABASE_URL"].split("://")[-1].rstrip("/")
        self.url = f"https://{host}/v2/pipeline"
        self.token = os.environ["TURSO_AUTH_TOKEN"]
        self.rows = []

    def cursor(self):
        return self

    def execute(self, sql, params=()):
        args = [{"type": "text", "value": str(p)} for p in params]
        body = {"requests": [
            {"type": "execute", "stmt": {"sql": sql, "args": args}},
            {"type": "close"},
        ]}
        request = urllib.request.Request(
            self.url,
            data=json.dumps(body).encode(),
            headers={"Authorization": f"Bearer {self.token}",
                     "Content-Type": "application/json"},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.load(response)["results"][0]
        if result["type"] == "error":
            raise RuntimeError(result["error"]["message"])
        rows = result["response"]["result"]["rows"]
        self.rows = [tuple(c.get("value") for c in row) for row in rows]
        return self

    def fetchone(self):
        return self.rows[0] if self.rows else None

    def commit(self):
        pass  # each statement saves immediately