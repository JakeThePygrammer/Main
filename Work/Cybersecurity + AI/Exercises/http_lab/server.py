import json
from http.server import HTTPServer, BaseHTTPRequestHandler
counter = 0

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        global counter
        counter += 1
        print(f"There has been {counter} GET requests so far.")
        print(f"The requested path is {self.path}.")
        content_type = "text/plain; charset=utf-8"
        if self.path == "/":
            status = 200
            message = "Welcome to our server!"
        elif self.path == "/status":
            status = 200
            message = "Server is online"
        elif self.path == "/health":
            status = 200
            message = "OK"
        elif self.path == "/about":
            status = 200
            message = "This server is being run locally on a local machine, and being accessed by the same machine."
        elif self.path == "/api/info":
            status = 200
            content_type = "application/json; charset=utf-8"
            message = json.dumps({"server": "http_lab_server", "status": "online"})
        else:
            status = 404
            message = "Page not found"

        body = message.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

server = HTTPServer(("127.0.0.1", 8000), Handler)
print("Server running on http://127.0.0.1:8000")
server.serve_forever()
