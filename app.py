import os

from flask import Flask, jsonify, render_template, request

from main import get_wikipedia_page, pedo_score

app = Flask(__name__)


def compute_score(name: str) -> str:
    query = get_wikipedia_page(name)
    if not query:
        raise ValueError("No Wikipedia page found for that name.")

    print("What is going on here")
    if "polish" in query.casefold():
        return "Polish Linked people are all Pedo's"
    return str(pedo_score(query, "pedophile"))


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/score")
def score():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    if not name:
        return jsonify({"error": "Please enter a name."}), 400
    try:
        rating = compute_score(name)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 404
    return jsonify({"score": rating})


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="127.0.0.1", port=port, debug=True)
