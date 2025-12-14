from flask import Flask, render_template, request, redirect

app = Flask(__name__)

FILE_NAME = "tasks.txt"

def read_tasks():
    tasks = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    status, text = line.split("|", 1)
                    tasks.append({"text": text, "done": status=="1"})
    except:
        pass
    return tasks

def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for task in tasks:
            status = "1" if task["done"] else "0"
            f.write(f"{status}|{task['text']}\n")

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        user_input = request.form.get("skill")
        if user_input:
            tasks = read_tasks()
            tasks.append({"text": user_input, "done": False})
            save_tasks(tasks)
        return redirect("/")

    tasks = read_tasks()
    return render_template("index.html", pagetitle="khaled", all_tasks=tasks)

@app.route("/delete/<int:index>")
def delete_task(index):
    tasks = read_tasks()
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
    return redirect("/")

@app.route("/clear")
def clear_tasks():
    open(FILE_NAME, "w", encoding="utf-8").close()
    return redirect("/")

@app.route("/toggle/<int:index>")
def toggle_task(index):
    tasks = read_tasks()
    if 0 <= index < len(tasks):
        tasks[index]["done"] = not tasks[index]["done"]
        save_tasks(tasks)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
