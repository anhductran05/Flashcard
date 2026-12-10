import http.client
import io
import json
import threading
import unittest
from unittest.mock import patch

import chat_server


class ChatTests(unittest.TestCase):
    def setUp(self):
        self.server = chat_server.ThreadingHTTPServer(("127.0.0.1", 0), chat_server.TutorHandler)
        thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(thread.join)
        self.addCleanup(self.server.shutdown)
        self.host = "127.0.0.1:" + str(self.server.server_port)
        self.enterContext(patch.object(chat_server, "HOST", self.host))
        self.enterContext(patch.object(chat_server, "API_KEY", "test-only"))
        self.upstream = self.enterContext(patch.object(chat_server, "urlopen"))

    def ask(self, messages):
        connection = http.client.HTTPConnection(self.host, timeout=5)
        self.addCleanup(connection.close)
        connection.request("POST", "/api/chat", json.dumps(messages), {
            "Origin": "http://" + self.host, "Content-Type": "application/json",
        })
        response = connection.getresponse()
        return response.status, response.read()

    def test_tutor_returns_text_and_preserves_conversation(self):
        messages = [
            {"role": "user", "content": "Journey nghĩa là gì?"},
            {"role": "assistant", "content": "Hành trình."},
            {"role": "user", "content": "Cho tôi ví dụ."},
        ]
        fixture = {"output": [{"content": [{"type": "output_text", "text": "Our journey begins."}]}]}
        self.upstream.return_value = io.BytesIO(json.dumps(fixture).encode())
        status, body = self.ask(messages)
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"reply": "Our journey begins."})
        self.assertEqual(json.loads(self.upstream.call_args.args[0].data)["input"], messages)

    def test_missing_key_leaves_external_service_unused(self):
        with patch.object(chat_server, "API_KEY", ""):
            status, _ = self.ask([{"role": "user", "content": "hello"}])
        self.assertEqual(status, 503)
        self.upstream.assert_not_called()

    def test_empty_question_is_rejected(self):
        status, _ = self.ask([{"role": "user", "content": "  "}])
        self.assertEqual(status, 400)
        self.upstream.assert_not_called()
