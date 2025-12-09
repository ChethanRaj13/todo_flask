from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

todo = []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        task = request.form.get("task")
        if task:
            todo.append(task)
        return redirect(url_for("index"))

    return render_template("index.html", todos=todo)

@app.route("/delete/<int:id>",methods=["POST"])
def delete(id):
    if 0 <= id < len(todo):
        todo.pop(id)
        return redirect(url_for("index"))
    
@app.route("/update/<int:id>", methods=["GET", "POST"])
def update(id):
    if request.method == "GET":
        return render_template("update.html", id=id, value=todo[id])
    
    new_task = request.form.get("task")
    if new_task:
        todo[id] = new_task
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
