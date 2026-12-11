import json
import platform


def _send(start_response, status, body):
    data = json.dumps(body).encode()
    start_response(status, [("Content-Type", "application/json"),
                            ("Content-Length", str(len(data)))])
    return [data]


def application(environ, start_response):
    path = environ.get("PATH_INFO", "/")
    if path == "/health":
        return _send(start_response, "200 OK", {"status": "ok"})
    if path == "/info":
        import psycopg2
        import zstandard
        return _send(start_response, "200 OK", {
            "service": "orders-api",
            "machine": platform.machine(),
            "db_driver": psycopg2.__version__.split()[0],
            "zstd": zstandard.__version__,
        })
    return _send(start_response, "404 Not Found", {"error": "not found"})
