from flask import Flask, render_template, request, jsonify
import json
import os
import random

app = Flask(__name__)

DATA_FOLDER = "data"


# -----------------------------
# Load JSON File
# -----------------------------
def load_unit(unit_no):
    filepath = os.path.join(DATA_FOLDER, f"unit{unit_no}.json")

    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    return None


# -----------------------------
# Home Page
# -----------------------------
@app.route("/")
def home():

    units = [
        {"id": 1, "name": "Unit-1"},
        {"id": 2, "name": "Unit-2"},
        {"id": 3, "name": "Unit-3"},
        {"id": 4, "name": "Unit-4"},
        {"id": 5, "name": "Unit-5"},
        {"id": 6, "name": "Unit-6"}
    ]

    return render_template(
        "home.html",
        units=units
    )


# -----------------------------
# Unit Page
# -----------------------------
@app.route("/unit/<int:unit_no>")
def unit_page(unit_no):

    data = load_unit(unit_no)

    if not data:
        return "Unit not found"

    return render_template(
        "unit.html",
        unit=data
    )


# -----------------------------
# Topic Details
# -----------------------------
@app.route("/topic/<int:unit_no>/<int:topic_id>")
def topic_page(unit_no, topic_id):

    data = load_unit(unit_no)

    if not data:
        return "Unit not found"

    topics = data.get("topics", [])

    if topic_id >= len(topics):
        return "Topic not found"

    topic = topics[topic_id]

    return render_template(
        "topic.html",
        topic=topic,
        unit_no=unit_no
    )


# -----------------------------
# 4 Marks Questions
# -----------------------------
@app.route("/unit/<int:unit_no>/4marks")
def four_marks(unit_no):

    data = load_unit(unit_no)

    questions = data.get("four_marks", [])

    return render_template(
        "question_list.html",
        title=f"Unit {unit_no} - 4 Marks",
        questions=questions
    )


# -----------------------------
# 8 Marks Questions
# -----------------------------
@app.route("/unit/<int:unit_no>/8marks")
def eight_marks(unit_no):

    data = load_unit(unit_no)

    questions = data.get("eight_marks", [])

    return render_template(
        "question_list.html",
        title=f"Unit {unit_no} - 8 Marks",
        questions=questions
    )


# -----------------------------
# 16 Marks Questions
# -----------------------------
@app.route("/unit/<int:unit_no>/16marks")
def sixteen_marks(unit_no):

    data = load_unit(unit_no)

    questions = data.get("sixteen_marks", [])

    return render_template(
        "question_list.html",
        title=f"Unit {unit_no} - 16 Marks",
        questions=questions
    )


# -----------------------------
# Important Questions
# -----------------------------
@app.route("/unit/<int:unit_no>/important")
def important_questions(unit_no):

    data = load_unit(unit_no)

    questions = data.get("important_questions", [])

    return render_template(
        "question_list.html",
        title=f"Unit {unit_no} Important Questions",
        questions=questions
    )


# -----------------------------
# Search
# -----------------------------
@app.route("/search")
def search():

    keyword = request.args.get("q", "").lower()

    results = []

    for unit_no in range(1, 7):

        data = load_unit(unit_no)

        if not data:
            continue

        # Search Topics
        for topic in data.get("topics", []):

            title = topic.get("title", "").lower()
            answer = topic.get("answer", "").lower()

            if keyword in title or keyword in answer:

                results.append({
                    "unit": unit_no,
                    "type": "Topic",
                    "title": topic.get("title")
                })

        # Search Questions
        sections = [
            "four_marks",
            "eight_marks",
            "sixteen_marks"
        ]

        for section in sections:

            for q in data.get(section, []):

                question = q.get("question", "").lower()

                if keyword in question:

                    results.append({
                        "unit": unit_no,
                        "type": section,
                        "title": q.get("question")
                    })

    return render_template(
        "search.html",
        keyword=keyword,
        results=results
    )


# -----------------------------
# Quiz Generator
# -----------------------------
@app.route("/quiz/<int:unit_no>")
def quiz(unit_no):

    data = load_unit(unit_no)

    pool = []

    pool.extend(data.get("four_marks", []))
    pool.extend(data.get("eight_marks", []))
    pool.extend(data.get("important_questions", []))

    random.shuffle(pool)

    quiz_questions = pool[:10]

    return render_template(
        "quiz.html",
        questions=quiz_questions,
        unit_no=unit_no
    )


# -----------------------------
# API
# -----------------------------
@app.route("/api/unit/<int:unit_no>")
def api_unit(unit_no):

    data = load_unit(unit_no)

    return jsonify(data)


# -----------------------------
# Error Page
# -----------------------------
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


# -----------------------------
# Run
# -----------------------------
if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )