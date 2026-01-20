# app.py
from flask import Flask, request, render_template
from chatbot import get_answer

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        user_query = request.form["query"]
        answer = get_answer(user_query)
        return render_template("index.html", query=user_query, answer=answer)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)