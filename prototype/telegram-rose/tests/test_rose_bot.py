"""Rose on Telegram, tested against a fake Telegram server on localhost. No token, no network.

SPDX-License-Identifier: Apache-2.0
"""
import json
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import rose_bot  # noqa: E402

SAMPLE = Path(__file__).resolve().parents[2] / "relationship-memory" / "examples" / "sample-memory"


class FakeTelegram:
    def __init__(self, updates):
        self.updates, self.sent, self.calls = list(updates), [], []
        fake = self

        class H(BaseHTTPRequestHandler):
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])) or b"{}")
                method = self.path.rsplit("/", 1)[-1]
                fake.calls.append(self.path)
                if method == "getUpdates":
                    res = [u for u in fake.updates if u["update_id"] >= body.get("offset", 0)]
                elif method == "sendMessage":
                    fake.sent.append(body); res = {"message_id": len(fake.sent)}
                else:
                    res = None
                out = json.dumps({"ok": True, "result": res}).encode()
                self.send_response(200); self.send_header("Content-Length", str(len(out))); self.end_headers()
                self.wfile.write(out)

            def log_message(self, *a):
                pass

        self.server = HTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.base = f"http://127.0.0.1:{self.server.server_port}"

    def close(self):
        self.server.shutdown()


def msg(uid, chat, text, kind="private", sender=None, lang=None):
    frm = {"id": chat if sender is None else sender}
    if lang:
        frm["language_code"] = lang
    return {"update_id": uid, "message": {"chat": {"id": chat, "type": kind}, "from": frm, "text": text}}


class TestRose(unittest.TestCase):
    def setUp(self):
        self.cfg = {"memory": SAMPLE, "allowed": {"111"}, "executor": "echo", "today": lambda: "2026-12-09"}
        self.state = {"offset": 0, "chats": {}, "pending": []}

    def down(self):
        def fail(executor, prompt):
            raise ConnectionError("down")
        orig, rose_bot.ask_model = rose_bot.ask_model, fail
        self.addCleanup(setattr, rose_bot, "ask_model", orig)

    def run_with(self, updates, cfg=None):
        fake = FakeTelegram(updates)
        try:
            rose_bot.run_once(rose_bot.Telegram("TOKEN-SECRET", fake.base), cfg or self.cfg, self.state, poll_timeout=0)
        finally:
            fake.close()
        return fake

    def test_owner_gets_an_answer_built_from_the_memory(self):
        fake = self.run_with([msg(1, 111, "the light is too strong")])
        self.assertEqual(len(fake.sent), 1)
        self.assertTrue(fake.sent[0]["text"].startswith("ECHO ["))
        self.assertIn("the light is too strong", fake.sent[0]["text"])
        self.assertNotIn("[0 memory entries]", fake.sent[0]["text"])
        self.assertEqual(self.state["offset"], 2)

    def test_stranger_is_refused_and_the_memory_is_not_read(self):
        called = []
        orig = rose_bot.build_prompt
        rose_bot.build_prompt = lambda *a, **k: called.append(1) or orig(*a, **k)
        try:
            fake = self.run_with([msg(1, 999, "what medication does she take?")])
        finally:
            rose_bot.build_prompt = orig
        self.assertEqual(fake.sent[0]["text"], rose_bot.REFUSAL)
        self.assertEqual(called, [])

    def test_restricted_entries_never_reach_the_model(self):
        prompt = rose_bot.build_prompt(SAMPLE, [], "hello", "2026-12-09")
        restricted = [p for p in SAMPLE.glob("*.md") if "classification: restricted" in p.read_text()]
        self.assertTrue(restricted)
        for p in restricted:
            body = p.read_text().split("---", 2)[2].strip()
            self.assertNotIn(body, prompt)
        self.assertIn("Today is 2026-12-09", prompt)   # the conversation's date, not the machine's

    def test_offline_keeps_the_message_and_answers_once_back(self):
        offline = dict(self.cfg, executor="missing-model")
        orig = rose_bot.ask_model

        def down(executor, prompt):
            raise ConnectionError("down")
        rose_bot.ask_model = down
        try:
            fake = self.run_with([msg(1, 111, "remind me of the blender speed")], offline)
            fake2 = self.run_with([], offline)            # still down: no second "I'm offline" message
        finally:
            rose_bot.ask_model = orig
        self.assertEqual(fake.sent[0]["text"], rose_bot.OFFLINE_REPLY)
        self.assertEqual(fake2.sent, [])
        self.assertEqual(len(self.state["pending"]), 1)
        fake3 = self.run_with([])                          # back online: the queued message is answered
        self.assertIn("blender speed", fake3.sent[0]["text"])
        self.assertEqual(self.state["pending"], [])

    def test_conversation_context_is_kept_short(self):
        for i in range(1, 10):
            self.run_with([msg(i, 111, f"message {i}")])
        self.assertLessEqual(len(self.state["chats"]["111"]), 2 * rose_bot.TURNS_KEPT)

    def test_token_never_appears_in_errors(self):
        tg = rose_bot.Telegram("TOKEN-SECRET", "http://127.0.0.1:9")
        with self.assertRaises(ConnectionError) as cm:
            tg.call("getUpdates", {}, timeout=1)
        self.assertNotIn("TOKEN-SECRET", str(cm.exception))


    # --- findings from the CaciqueIA's static reading (09/12/2026), each checked here ---
    def test_1_a_written_answer_survives_a_failed_send(self):
        fake = FakeTelegram([msg(1, 111, "hello")])
        fake.server.shutdown(); fake.server.server_close()   # Telegram vanishes after the update
        tg = rose_bot.Telegram("T", fake.base)
        rose_bot.answer(tg, self.cfg, self.state, "111", "hello")
        self.assertEqual(len(self.state["outbox"]), 1)
        fake2 = self.run_with([])                              # back: sent exactly once
        self.assertEqual(len([m for m in fake2.sent if "hello" in m["text"]]), 1)
        self.assertEqual(self.state["outbox"], [])

    def test_1b_state_is_saved_after_each_update(self):
        saves = []
        self.run_with([msg(1, 111, "a"), msg(2, 111, "b")], dict(self.cfg, save=lambda: saves.append(self.state["offset"])))
        self.assertEqual(saves[-2:], [2, 3])                    # a crash after "a" won't answer it twice

    def test_2_a_long_outage_does_not_hold_up_the_loop(self):
        self.down()
        self.run_with([msg(1, 111, "one"), msg(2, 111, "two")])
        calls = []
        rose_bot.ask_model = lambda e, p: calls.append(1) or (_ for _ in ()).throw(ConnectionError())
        self.run_with([msg(3, 111, "three")])
        self.assertEqual(len(calls), 1)                         # one probe per cycle, not one per message
        self.assertEqual([p["text"] for p in self.state["pending"]], ["one", "two", "three"])  # order kept

    def test_3_state_file_is_owner_only(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "rose" / "state.json"
            rose_bot.save_state(p, self.state)
            self.assertEqual(p.stat().st_mode & 0o777, 0o600)
            self.assertEqual(p.parent.stat().st_mode & 0o777, 0o700)

    def test_4_groups_and_other_senders_are_refused(self):
        fake = self.run_with([msg(1, 111, "in a group", kind="group"), msg(2, 111, "someone else", sender=999)])
        self.assertEqual([m["text"] for m in fake.sent], [rose_bot.REFUSAL, rose_bot.REFUSAL])

    def test_5_time_of_day_and_offset_reach_the_prompt(self):
        now = rose_bot.now_text()
        self.assertRegex(now, r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}, \w+ \(UTC[+-]\d{4}\)$")
        self.assertIn("don't assume the time of day", rose_bot.build_prompt(SAMPLE, [], "oi", "2026-12-09"))
        self.assertNotIn("don't assume", rose_bot.build_prompt(SAMPLE, [], "oi", now))

    def test_6_fixed_messages_follow_the_person_language(self):
        self.down()
        fake = self.run_with([msg(1, 111, "oi", lang="pt-br"), msg(2, 999, "oi", lang="pt-BR")])
        self.assertEqual(fake.sent[0]["text"], rose_bot.MESSAGES["pt"]["offline"])
        self.assertEqual(fake.sent[1]["text"], rose_bot.MESSAGES["pt"]["refusal"])


    def test_8_supervisor_restarts_rose_and_holds_no_token(self):
        import plistlib
        import rose_setup
        with tempfile.TemporaryDirectory() as d:
            orig = Path.home
            Path.home = staticmethod(lambda: Path(d))
            try:
                plist = rose_setup.write_agent(SAMPLE, "111")
            finally:
                Path.home = orig
            data = plistlib.loads(plist.read_bytes())
        self.assertTrue(data["KeepAlive"] and data["RunAtLoad"])
        self.assertEqual(data["EnvironmentVariables"]["ROSE_ALLOWED_CHAT_IDS"], "111")
        self.assertNotIn("TELEGRAM_BOT_TOKEN", data["EnvironmentVariables"])


if __name__ == "__main__":
    unittest.main()
