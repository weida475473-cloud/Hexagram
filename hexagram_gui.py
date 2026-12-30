#!/usr/bin/env python3
"""本機網頁介面：透過 localhost 執行同目錄的 hexagram.c。"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "hexagram.c"
BINARY = ROOT / "hexagram"
HTML = ROOT / "hexagram.html"
HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "8765"))


def build_program():
    if not SOURCE.is_file():
        raise RuntimeError(f"找不到 C 原始碼：{SOURCE}")
    gcc = shutil.which("gcc")
    if gcc is None:
        raise RuntimeError("找不到 gcc。請先安裝 GCC，或確認 gcc 已加入 PATH。")

    result = subprocess.run(
        [gcc, str(SOURCE), "-o", str(BINARY)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
    )
    if result.returncode != 0:
        details = result.stderr.strip() or "編譯器沒有提供錯誤訊息。"
        raise RuntimeError(f"編譯 hexagram.c 失敗：\n{details}")
    if result.stderr.strip():
        print(result.stderr.strip(), file=sys.stderr)


class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path not in ("/", "/hexagram.html"):
            self.send_error(404)
            return
        try:
            body = HTML.read_bytes()
        except OSError as exc:
            self.send_json(500, {"error": f"讀取 HTML 失敗：{exc}"})
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/divine":
            self.send_error(404)
            return
        try:
            result = subprocess.run(
                [str(BINARY)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=10,
            )
        except subprocess.TimeoutExpired:
            self.send_json(504, {"error": "C 程式執行逾時。"})
            return
        except OSError as exc:
            self.send_json(500, {"error": f"無法執行 C 程式：{exc}"})
            return

        if result.returncode != 0:
            details = result.stderr.strip() or f"程式結束代碼：{result.returncode}"
            self.send_json(500, {"error": details})
            return

        values = {}
        for line in result.stdout.splitlines():
            for key, prefix in (("upper", "上卦:"), ("lower", "下卦:"), ("changing", "變爻:")):
                if line.startswith(prefix):
                    values[key] = line[len(prefix):].strip()

        if len(values) != 3:
            self.send_json(500, {"error": "沒有從 C 程式輸出中讀到完整的起卦結果。"})
            return
        self.send_json(200, values)

    def log_message(self, fmt, *args):
        print(f"[hexagram GUI] {self.address_string()} - {fmt % args}")


def main():
    try:
        build_program()
        server = ThreadingHTTPServer((HOST, PORT), Handler)
    except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"啟動失敗：{exc}", file=sys.stderr)
        return 1

    print("已編譯 hexagram.c。")
    print(f"服務正在 {HOST}:{PORT} 執行。")
    if HOST == "127.0.0.1":
        print(f"請在瀏覽器開啟：http://{HOST}:{PORT}/")
        print("保持這個終端機開啟；按 Ctrl+C 可停止服務。")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止服務。")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
