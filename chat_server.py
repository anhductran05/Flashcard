"""Run the Flashcard app with optional OpenAI tutoring on localhost."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


PAGE = Path(__file__).with_name("index.html")
API_KEY = os.environ.get("OPENAI_API_KEY", "").strip()
ADDRESS = ("127.0.0.1", 8718)
HOST = f"{ADDRESS[0]}:{ADDRESS[1]}"


class TutorHandler(BaseHTTPRequestHandler):
    def send_body(self, status, content, content_type="application/json; charset=utf-8"):
        body = content.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.split("?")[0] not in ("/", "/index.html"):
            return self.send_error(404)
        page = PAGE.read_text(encoding="utf-8-sig")
        if API_KEY:
            page = page.replace('<html lang="vi">', '<html lang="vi" data-ai="on">', 1)
        self.send_body(200, page, "text/html; charset=utf-8")

    def do_POST(self):
        if self.path != "/api/chat":
            return self.send_error(404)
        if self.headers.get("Host") != HOST or self.headers.get("Origin") != f"http://{HOST}":
            return self.send_error(403)
        if self.headers.get_content_type() != "application/json":
            return self.send_error(415)
        if not API_KEY:
            return self.send_error(503)
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 60000:
                return self.send_error(413)
            messages = json.loads(self.rfile.read(size))
            if not isinstance(messages, list) or not 1 <= len(messages) <= 9:
                return self.send_error(400)
            for msg in messages:
                if (not isinstance(msg, dict) or set(msg) != {"role", "content"}
                        or msg["role"] not in ("user", "assistant")
                        or not isinstance(msg["content"], str)
                        or not 0 < len(msg["content"].strip()) <= 4000):
                    return self.send_error(400)
            if messages[-1]["role"] != "user":
                return self.send_error(400)
        except (ValueError, UnicodeError):
            return self.send_error(400)
        payload = {
            "model": os.environ.get("OPENAI_MODEL", "gpt-5-mini"),
            "instructions": "Bạn là gia sư tiếng Anh cho người Việt. Giải thích từ vựng ngắn gọn bằng tiếng Việt và cho ví dụ tiếng Anh phù hợp.",
            "input": messages,
            "max_output_tokens": 1400,
            "store": False,
        }
        request = Request("https://api.openai.com/v1/responses",
                          data=json.dumps(payload).encode(),
                          headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"})
        try:
            with urlopen(request, timeout=60) as response:
                result = json.load(response)
            reply = "\n".join(part["text"] for item in result.get("output", [])
                              for part in item.get("content", []) if part.get("type") == "output_text")
            if not reply.strip():
                return self.send_error(502)
            self.send_body(200, json.dumps({"reply": reply}))
        except HTTPError as error:
            self.send_error(error.code if error.code in (401, 403, 429) else 502)
        except (TimeoutError, URLError, ValueError):
            self.send_error(502)


if __name__ == "__main__":
    print(f"Lá từ: http://{HOST}", flush=True)
    ThreadingHTTPServer(ADDRESS, TutorHandler).serve_forever()
