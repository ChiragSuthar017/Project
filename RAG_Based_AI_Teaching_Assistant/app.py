from flask import Flask, request, jsonify, render_template
from process_incoming import answer_question

app = Flask(__name__)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Handle user questions
@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json(silent=True) or {}

    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "Please enter a question."}), 400

    try:
        answer = answer_question(question)

        return jsonify({
            "answer": answer
        })

    except Exception:
        app.logger.exception("Question processing failed.")

        return jsonify({
            "error": "Something went wrong. Please check Flask and Ollama."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
