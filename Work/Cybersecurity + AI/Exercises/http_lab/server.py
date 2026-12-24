from datetime import datetime, timedelta
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
counter = 0
window = timedelta(seconds=10)
requests_log = []
file = open("server_logs.txt", "a")
file.write(f"\nNew run at {datetime.now()} : \n")
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        requestsin10 = []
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
        now = datetime.now()
        cutoff = now - window
        for item in requests_log:
            if item[0] >= cutoff:
                requestsin10.append(item[1])
        counted = {}
        for item in requestsin10:
            if item in counted:
                counted[item] += 1
            else:
                counted[item] = 1
        body = message.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
        text = f"{counter}|{datetime.now()}|{status}|{self.address_string()}|{self.command}\n"
        print(text)
        requests_log.append((datetime.now(), self.address_string()))
        file.write(text)
        file.flush()

server = HTTPServer(("127.0.0.1", 8000), Handler)
print("Server running on http://127.0.0.1:8000")
server.serve_forever()

#FINISH