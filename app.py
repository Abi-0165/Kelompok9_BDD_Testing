from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

tasks = []

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My To-Do List</title>
    <!-- Bootstrap -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">

<div class="container mt-5">
    <div class="card shadow-lg border-0 rounded-4">
        <div class="card-body p-4">
            <h2 class="text-center text-primary mb-4">📝 Taskify </h2>
            <p class="text-center mb-4">Your personal task manager</p>
            
            <!-- Form tambah tugas -->
            <form method="post" action="/add" class="d-flex mb-3">
                <input type="text" name="task" class="form-control me-2" placeholder="Enter a task..." required>
                <button type="submit" class="btn btn-primary px-4">Add</button>
            </form>

            {% if tasks %}
            <!-- Daftar tugas -->
            <ul class="list-group">
                {% for t in tasks %}
                <li class="list-group-item d-flex justify-content-between align-items-center">
                    <span>{{ t }}</span>
                    <form method="post" action="/delete" class="m-0">
                        <input type="hidden" name="task" value="{{ t }}">
                        <button type="submit" class="btn btn-sm btn-outline-danger">Delete</button>
                    </form>
                </li>
                {% endfor %}
            </ul>
            {% else %}
            <p class="text-center text-muted">Belum ada tugas. Tambahkan yuk!</p>
            {% endif %}
        </div>
    </div>
</div>

<!-- Bootstrap JS -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>

</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML, tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("task")
    if task:
        tasks.append(task)
    return redirect(url_for("index"))

@app.route("/delete", methods=["POST"])
def delete():
    task = request.form.get("task")
    if task in tasks:
        tasks.remove(task)
    return redirect(url_for("index"))

# Route tambahan untuk reset data (buat testing)
@app.route("/clear")
def clear():
    tasks.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
