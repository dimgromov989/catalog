from http.server import HTTPServer, BaseHTTPRequestHandler


hostName = "localhost"
serverPort = 8080


class MyServer(BaseHTTPRequestHandler):

   def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        try:
            with open("contacts.html", "r", encoding="utf-8") as file:
                html_content = file.read()
                self.wfile.write(bytes(html_content, "utf-8"))
        except FileNotFoundError:
            self.wfile.write(bytes("<h1>File not found</h1>", "utf-8"))

   def do_POST(self):
       content_length = int(self.headers['Content-Length'], 0)
       post_data = self.rfile.read(content_length)
       decoded_data = post_data.decode('utf-8')
       self.send_response(200)
       self.send_header("Content-type", "text/html")
       self.end_headers()
       response = f"<h1>Данные получены!</h1><p>{decoded_data}</p>"
       self.wfile.write(bytes(response, "utf-8"))


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print(f"Server started http://{hostName}:{serverPort}")

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")
        webServer.server_close()