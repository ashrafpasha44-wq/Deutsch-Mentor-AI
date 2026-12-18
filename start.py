"""Start Deutsch Mentor on your own computer.

Run:   python start.py
Then the app opens at http://localhost:8765/index.html
Using localhost (instead of double-clicking the file) lets the browser
remember your microphone permission.
"""
import http.server
import os
import socketserver
import threading
import webbrowser

os.chdir(os.path.dirname(os.path.abspath(__file__)))
PORT = 8765
socketserver.TCPServer.allow_reuse_address = True


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as server:
    url = f"http://localhost:{PORT}/index.html"
    print(f"Deutsch Mentor is running at {url}")
    print("Use Chrome or Edge. Press Ctrl+C to stop.")
    threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
