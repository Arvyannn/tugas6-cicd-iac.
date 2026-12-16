import os
from flask import Flask, jsonify, request

app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "local")


@app.route("/")
def index():
    return jsonify({
        "application": "Platform Kuis Kampus",
        "version": VERSION,
        "message": "Aplikasi berjalan"
    })


@app.route("/health")
def health():
    if os.getenv("HEALTH_FAIL", "false").lower() == "true":
        return jsonify({"status": "unhealthy"}), 500

    return jsonify({
        "status": "healthy",
        "version": VERSION
    }), 200


@app.route("/api/quiz", methods=["POST"])
def submit_quiz():
    data = request.get_json(silent=True) or {}

    if "answer" not in data:
        return jsonify({
            "error": "Field answer wajib diisi"
        }), 422

    answer = str(data["answer"]).strip()

    if not answer:
        return jsonify({
            "error": "Jawaban tidak boleh kosong"
        }), 422

    return jsonify({
        "message": "Jawaban berhasil diterima",
        "answer": answer
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
