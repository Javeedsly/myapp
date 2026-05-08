from http.server import HTTPServer, BaseHTTPRequestHandler
import datetime, os

class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args): pass
    def do_GET(self):
        content = f"""<!DOCTYPE html>
<html><body style="font-family:sans-serif;background:#0f172a;color:#e2e8f0;padding:40px">
<h1>🦭 Podman Rootless Container</h1>
<p>Container ID: {os.environ.get('HOSTNAME', 'unknown')}</p>
<p>UID: {os.getuid()}</p>
<p>Time: {datetime.datetime.now()}</p>
</body></html>""".encode()
        self.send_response(200)
        self.send_header('Content-Type', 'text/html')
        self.end_headers()
        self.wfile.write(content)

HTTPServer(('0.0.0.0', 8080), Handler).serve_forever()
