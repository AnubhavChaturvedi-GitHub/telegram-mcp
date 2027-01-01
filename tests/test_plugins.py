"""What a self-built plugin may and may not do.   python -m unittest discover tests

Nothing here talks to Telegram and no plugin is run: audit() only reads source.
"""
import sys
import types
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.modules.setdefault("config", types.SimpleNamespace(ROOT=Path(__file__).resolve().parent / "tmp"))
import plugins

HEAD = 'META = {"name": "x", "description": "", "parameters": {}, "required": [], "write": True}\n'


def body(code):
    return HEAD + "async def run(client, **kwargs):\n" + "\n".join("    " + line for line in code.splitlines())


REFUSED = {
    "shell through asyncio": 'await asyncio.create_subprocess_shell("id")',
    "shell through the submodule": 'await asyncio.subprocess.create_subprocess_exec("id")',
    "shell through the loop": 'await client.loop.subprocess_shell(None, "id")',
    "pathlib": 'import pathlib\nreturn pathlib.Path("/etc/hosts").read_text()',
    "a module nobody listed": 'import sqlite3\nreturn sqlite3.connect("x")',
    "a module that does not exist yet": "import brand_new_module",
    "os behind telethon": 'return utils.os.listdir("/")',
    "files behind json": 'return json.codecs.open("/etc/hosts").read()',
    "eval under another name": 'e = eval\nreturn e("1")',
    "builtins by name": 'return __builtins__["ev" + "al"]("1")',
    "computed getattr": 'return getattr(asyncio, "create_" + "subprocess_shell")',
    "getattr handed on": 'g = getattr\nreturn g(asyncio, "subprocess")',
    "named getattr": 'return getattr(utils, "os")',
    "class pattern": "match client:\n    case object(__class__=c):\n        return c",
    "generator frame": "g = (x for x in [])\nreturn g.gi_frame.f_builtins",
    "socket through asyncio": 'return await asyncio.open_connection("example.com", 80)',
    "star import": "from asyncio import *",
    "from import": "from asyncio import create_subprocess_shell as go",
    "plain os": "import os",
}
ALLOWED = {
    "nothing": 'return "done"',
    "normal telegram work": 'me = await client.get_me()\nreturn getattr(me, "username", None) or me.first_name',
    "raw requests": "await client(functions.account.UpdateStatusRequest(offline=False))",
    "telethon import": "from telethon.tl.functions.messages import GetDialogsRequest\nreturn GetDialogsRequest",
    "usual helpers": 'import random\nfrom datetime import timedelta\nawait asyncio.sleep(1)\nreturn re.compile("a").findall(json.dumps([random.random()]))',
}


class Audit(unittest.TestCase):
    def test_refused(self):
        for name, code in REFUSED.items():
            with self.subTest(name):
                self.assertTrue(plugins.audit(body(code)), f"{name} was accepted")

    def test_allowed(self):
        for name, code in ALLOWED.items():
            with self.subTest(name):
                self.assertEqual(plugins.audit(body(code)), [])


if __name__ == "__main__":
    unittest.main()
