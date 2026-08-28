from flask import Flask, render_template, request

app = Flask(__name__)

questions = [
    {
        "question": "What does CPU stand for?",
        "options": [
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Program Unit",
            "Control Processing Unit"
        ],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which language is used for web page structure?",
        "options": [
            "Python",
            "HTML",
            "Java",
            "C++"
        ],
        "answer": "HTML"
    },
    {
        "question": "Which cloud model provides software through the internet?",
        "options": [
            "IaaS",
            "PaaS",
            "SaaS",
            "LAN"
        ],
        "answer": "SaaS"
    },
    {
        "question": "Which company provides AWS?",
        "options": [
            "Google",
            "Microsoft",
            "Amazon",
            "Apple"
        ],
        "answer": "Amazon"
    },
    {
        "question": "Which database is commonly used with cloud applications?",
        "options": [
            "MySQL",
            "Notepad",
            "Paint",
            "Calculator"
        ],
        "answer": "MySQL"
    }
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/exam", methods=["POST"])
def exam():
    name = request.form.get("name")
    return render_template("exam.html", questions=questions, name=name)


@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")

    score = 0

    for i, question in enumerate(questions):
        answer = request.form.get(f"question{i}")

        if answer == question["answer"]:
            score += 1

    return render_template(
        "result.html",
        name=name,
        score=score,
        total=len(questions)
    )


if __name__ == "__main__":
    app.run(debug=True)