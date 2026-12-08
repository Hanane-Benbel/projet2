from threading import Lock

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# Stockage en memoire (simple, suffisant pour ce projet)
_tasks = []
_next_id = 1
_lock = Lock()


def reset_tasks():
    """Vide la liste (utilise par les tests)."""
    global _tasks, _next_id
    with _lock:
        _tasks = []
        _next_id = 1


def _find(task_id):
    return next((t for t in _tasks if t["id"] == task_id), None)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify(status="ok"), 200


@app.route("/api/tasks", methods=["GET"])
def list_tasks():
    return jsonify(_tasks)


@app.route("/api/tasks", methods=["POST"])
def create_task():
    global _next_id
    data = request.get_json(silent=True) or {}
    title = str(data.get("title", "")).strip()
    if not title:
        return jsonify(error="Le titre est obligatoire"), 400
    with _lock:
        task = {"id": _next_id, "title": title, "done": False}
        _next_id += 1
        _tasks.append(task)
    return jsonify(task), 201


@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json(silent=True) or {}
    with _lock:
        task = _find(task_id)
        if task is None:
            return jsonify(error="Tache introuvable"), 404
        if "title" in data:
            title = str(data["title"]).strip()
            if not title:
                return jsonify(error="Le titre est obligatoire"), 400
            task["title"] = title
        if "done" in data:
            task["done"] = bool(data["done"])
        return jsonify(task)


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    with _lock:
        task = _find(task_id)
        if task is None:
            return jsonify(error="Tache introuvable"), 404
        _tasks.remove(task)
    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
