
import http.server
import time    
from prometheus_client import start_http_server, Gauge

#REQUEST_COUNT = Counter("app_request_count", "Total HTTP request count",['python_custom_app','endpoint'])

REQUEST_IN_PROGRESS = Gauge('request_in_progress', "Number of Live Request on Application")
REQUEST_LAST_EXECUTED = Gauge('request_last_served', "Time the application was last served")

class HandleRequest(http.server.BaseHTTPRequestHandler):
    @REQUEST_IN_PROGRESS.track_inprogress()
    def do_GET(self):
        #REQUEST_COUNT.inc()
        #REQUEST_COUNT.labels('get_function',self.path).inc()
        #REQUEST_IN_PROGRESS.inc()
        time.sleep(5)
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(bytes(
            "<html><head><title>First Application</title></head>"
            "<body style='color: #333; margin-top: 30px;'>"
            "<center><h2>Welcome to our First Python Application.</h2></center>"
            "</body></html>", "utf-8"
        ))
        self.wfile.close()
        REQUEST_LAST_EXECUTED.set(time.time())
        REQUEST_IN_PROGRESS.dec()

if __name__ == "__main__":
    # Start Prometheus metrics server on port 8000
    start_http_server(8000)

    # Start HTTP server on port 5000
    server = http.server.HTTPServer(('0.0.0.0', 5000), HandleRequest)
    server.serve_forever()
