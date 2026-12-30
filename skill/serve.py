#!/usr/bin/env python3
"""Serve a prototype folder on localhost and reload the open page when a file changes.

Usage: python3 serve.py <prototype folder> [port] [--background]

The reload script is added to the HTML as it is served. Files on disk are never touched.
With --background it prints the address and the process id, and keeps running on its own.
If that folder already has a server, it prints that one instead of starting another.
It stops by itself after three days with no page open.
"""
import http.client
import http.server
import json
import os
import subprocess
import sys
import threading
import time
import zlib

PORTS = 20  # how many to try from the first one
IDLE_LIMIT = 3 * 24 * 60 * 60  # seconds: long enough to come back after a weekend

SNIPPET = b"""<script>
(() => {
  let seen;
  setInterval(async () => {
    try {
      const now = await (await fetch('/__version')).text();
      // The first part is the folder: if another prototype took this port, stay as you are.
      if (seen !== undefined && now.split(' ')[0] !== seen.split(' ')[0]) return;
      if (seen !== undefined && now !== seen) location.reload();
      seen = now;
    } catch {} // server stopped: keep the page as it is
  }, 500);
})();
</script>
"""


def version(root):
    """Changes when any file is edited, added or removed."""
    files = []
    for folder, _, names in os.walk(root):
        for name in names:
            path = os.path.join(folder, name)
            try:
                info = os.stat(path)
            except FileNotFoundError:
                continue
            files.append((path, info.st_mtime_ns, info.st_size))
    return f"{zlib.crc32(root.encode())} {hash(tuple(sorted(files)))}"


class Handler(http.server.SimpleHTTPRequestHandler):
    last_request = time.monotonic()

    def do_GET(self):
        Handler.last_request = time.monotonic()  # an open page asks twice a second
        if self.path == "/__version":
            return self.reply(version(self.directory).encode(), "text/plain")
        if self.path == "/__server":
            return self.reply(json.dumps({"root": self.directory, "pid": os.getpid()}).encode(), "application/json")
        path = self.translate_path(self.path)
        if os.path.isdir(path):
            path = os.path.join(path, "index.html")
        if path.endswith(".html") and os.path.isfile(path):
            with open(path, "rb") as file:
                html = file.read()
            head, tag, tail = html.rpartition(b"</body>")
            page = head + SNIPPET + tag + tail if tag else html + SNIPPET
            return self.reply(page, "text/html; charset=utf-8")
        super().do_GET()

    def reply(self, body, kind):
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args):
        pass


def stop_when_idle(server):
    while time.monotonic() - Handler.last_request < IDLE_LIMIT:
        time.sleep(min(60, IDLE_LIMIT))
    server.shutdown()


def already_running(root, first):
    """The address and process id of the server this folder already has, if any."""
    for port in range(first, first + PORTS):
        connection = http.client.HTTPConnection("127.0.0.1", port, timeout=1)
        try:
            connection.request("GET", "/__server")
            server = json.loads(connection.getresponse().read())
            if server["root"] == root:
                return f"http://127.0.0.1:{port}/", server["pid"]
        except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError):
            continue  # free, or something else is there
        finally:
            connection.close()


def start_in_background(root, port):
    """Run this same script as a separate process, so it outlives the one that started it."""
    running = already_running(root, port)
    if running:
        print(running[0])
        print(f"Process id: {running[1]}")
        return
    child = subprocess.Popen(
        [sys.executable, os.path.abspath(__file__), root, str(port)],
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        start_new_session=True, text=True,
    )
    address = child.stdout.readline().strip()
    if not address:
        sys.exit(f"The server did not start. Run it without --background to see why: {root}")
    print(address)
    print(f"Process id: {child.pid}")


def main():
    args = [arg for arg in sys.argv[1:] if arg != "--background"]
    if len(args) not in (1, 2):
        sys.exit(__doc__)
    root = os.path.realpath(args[0])
    if not os.path.isfile(os.path.join(root, "index.html")):
        sys.exit(f"No index.html in {root}")
    port = args[1] if len(args) == 2 else "4170"
    if not port.isdigit() or not 1024 <= int(port) <= 65000:
        sys.exit("The port has to be a number between 1024 and 65000")
    first = int(port)
    if "--background" in sys.argv:
        return start_in_background(root, first)

    def handler(*args):
        return Handler(*args, directory=root)

    for port in range(first, first + PORTS):
        try:
            server = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
            break
        except OSError:
            continue
    else:
        sys.exit(f"No free port from {first} to {first + PORTS - 1}")
    print(f"http://127.0.0.1:{port}/", flush=True)  # not localhost: it can lead to another server on IPv6
    threading.Thread(target=stop_when_idle, args=(server,), daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
