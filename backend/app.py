from uuid import uuid4

from flask import Flask, g, jsonify

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 15 * 1024 * 1024


@app.before_request
def assign_request_id():
    g.request_id = uuid4().hex


@app.after_request
def set_headers(response):
    response.headers["X-Request-ID"] = g.request_id
    response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/api/health")
def health():
    return jsonify(status="ok")


def pending():
    return jsonify(error={
        "code": "NOT_IMPLEMENTED",
        "message": "아직 구현되지 않은 기능입니다.",
        "field": None,
        "requestId": g.request_id,
    }), 501


@app.post("/api/chef/chat")
def chat():
    return pending()


@app.post("/api/scan")
def scan():
    return pending()
