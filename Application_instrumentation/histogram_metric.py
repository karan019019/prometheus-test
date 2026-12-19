import http.server
import time
from prometheus_client import start_http_server, Histogram

REQUEST_LATENCY_TIME = Histogram('request_latency_time', 'Response latency in seconds')

class HandleRequest(http.server.BaseHTTPRequestHandler):
    @REQUEST_LATENCY_TIME.time()
    def do_GET(self):
        startTime = time.time()
        self.send_response(200)
        time.sleep(3)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(bytes(
            "<html><head><title>First Application</title></head>"
            "<body style='color: #333; margin-top: 30px;'>"
            "<center><h2>Welcome to our First Python Application.</h2></center>"
            "</body></html>", "utf-8"
        ))
        end_Time = time.time() - startTime
        REQUEST_LATENCY_TIME.observe(end_Time)

if __name__ == "__main__":
    # Start Prometheus metrics server on port 8000
    start_http_server(8000)

    # Start HTTP server on port 5000
    server = http.server.HTTPServer(('0.0.0.0', 5000), HandleRequest)
    server.serve_forever()
