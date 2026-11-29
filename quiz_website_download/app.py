from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "quizzone-local-development-key-change-before-deployment"

questions = [
    {
        "question": "1. What does HTML stand for?",
        "options": [
            "Hyper Text Markup Language",
            "High Text Machine Language",
            "Hyper Tool Markup Language",
            "Home Text Markup Language"
        ],
        "answer": "Hyper Text Markup Language"
    },
    {
        "question": "2. Which language styles a website?",
        "options": ["Python", "CSS", "SQL", "C++"],
        "answer": "CSS"
    },
    {
        "question": "3. Which language runs the backend of this website?",
        "options": ["HTML", "CSS", "Python", "XML"],
        "answer": "Python"
    },
    {
        "question": "4. Which HTML tag creates a hyperlink?",
        "options": ["<link>", "<a>", "<href>", "<url>"],
        "answer": "<a>"
    },
    {
        "question": "5. Which CSS property changes text colour?",
        "options": ["font-style", "background", "color", "text-size"],
        "answer": "color"
    },
    {
        "question": "6. Which HTML tag creates a paragraph?",
        "options": ["<h1>", "<p>", "<div>", "<br>"],
        "answer": "<p>"
    },
    {
        "question": "7. Which symbol starts a Python comment?",
        "options": ["//", "/*", "#", "<!--"],
        "answer": "#"
    },
    {
        "question": "8. Which Python function displays output?",
        "options": ["input()", "print()", "show()", "displayText()"],
        "answer": "print()"
    },
    {
        "question": "9. Which HTML tag displays an image?",
        "options": ["<image>", "<picture-src>", "<img>", "<src>"],
        "answer": "<img>"
    },
    {
        "question": "10. Which CSS property changes background colour?",
        "options": ["color", "background-color", "font-color", "bg-style"],
        "answer": "background-color"
    },
    {
        "question": "11. Which data type stores True or False?",
        "options": ["String", "Integer", "Boolean", "List"],
        "answer": "Boolean"
    },
    {
        "question": "12. Which Python keyword defines a function?",
        "options": ["function", "define", "def", "func"],
        "answer": "def"
    },
    {
        "question": "13. Which HTML tag creates an unordered list?",
        "options": ["<ol>", "<ul>", "<li>", "<list>"],
        "answer": "<ul>"
    },
    {
        "question": "14. What does CSS stand for?",
        "options": [
            "Computer Style Sheets",
            "Creative Style System",
            "Cascading Style Sheets",
            "Colourful Styling Syntax"
        ],
        "answer": "Cascading Style Sheets"
    },
    {
        "question": "15. Which Python data type stores key-value pairs?",
        "options": ["List", "Tuple", "Dictionary", "Set"],
        "answer": "Dictionary"
    }
]

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    # Starting/restarting the quiz clears the previous attempt.
    if request.args.get("restart") == "1" or "quiz_index" not in session:
        session["quiz_index"] = 0
        session["quiz_score"] = 0

    if request.method == "POST":
        index = session.get("quiz_index", 0)

        # Reject invalid or out-of-order submissions.
        if index >= len(questions):
            return redirect(url_for("result"))

        selected_answer = request.form.get("answer")
        if selected_answer not in questions[index]["options"]:
            return redirect(url_for("quiz"))

        if selected_answer == questions[index]["answer"]:
            session["quiz_score"] = session.get("quiz_score", 0) + 1

        session["quiz_index"] = index + 1

        if session["quiz_index"] >= len(questions):
            return redirect(url_for("result"))

        return redirect(url_for("quiz"))

    index = session.get("quiz_index", 0)
    if index >= len(questions):
        return redirect(url_for("result"))

    return render_template(
        "quiz.html",
        question=questions[index],
        question_number=index + 1,
        total_questions=len(questions),
        progress=((index + 1) / len(questions)) * 100
    )


@app.route("/result")
def result():
    # Do not show a result page until all questions have been answered.
    if session.get("quiz_index", 0) < len(questions):
        return redirect(url_for("quiz"))

    score = session.get("quiz_score", 0)
    return render_template(
        "result.html",
        score=score,
        total=len(questions),
        percentage=round(score / len(questions) * 100)
    )

if __name__ == "__main__":
    app.run(debug=True)