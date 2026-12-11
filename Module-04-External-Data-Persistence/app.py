
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


books = [
    {"id": 1, "title": "The Alchemist", "author": "Paulo Coelho", "rating": 5},
    {"id": 2, "title": "Atomic Habits", "author": "James Clear", "rating": 4},
    {"id": 3, "title": "Becoming", "author": "Michelle Obama", "rating": 5},
    {"id": 4, "title": "Not About a Boy", "author": "Myah Hollis", "rating": 5}
]


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/goodbooks", methods=["GET"])
def get_books():
    return jsonify(books)


@app.route("/goodbooks/<int:book_id>", methods=["GET"])
def get_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return jsonify(book)
    return jsonify({"error": "Book not found"}), 404


@app.route("/goodbooks", methods=["POST"])
def add_book():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON body"}), 400

    title = data.get("title")
    author = data.get("author")
    rating = data.get("rating")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Title is required"}), 400

    if not isinstance(author, str) or not author.strip():
        return jsonify({"error": "Author is required"}), 400

    if type(rating) not in (int, float) or not 1 <= rating <= 5:
        return jsonify({"error": "Rating must be between 1 and 5"}), 400

    new_book = {
        "id": max((book["id"] for book in books), default=0) + 1,
        "title": title.strip(),
        "author": author.strip(),
        "rating": rating
    }

    books.append(new_book)
    return jsonify(new_book), 201


@app.route("/goodbooks/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return jsonify({"message": "Book deleted"})

    return jsonify({"error": "Book not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
