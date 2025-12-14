import os
from flask import Flask, request, render_template
from recommender import recommend_by_mood

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    recommendations = None
    mood = ""
    page = 1

    # -------- POST: new search --------
    if request.method == "POST":
        mood = request.form.get("mood")
        page = 1  # reset page on new search

        min_rating = request.form.get("min_rating")
        start_year = request.form.get("start_year")
        end_year = request.form.get("end_year")
        sort_by = request.form.get("sort_by", "relevance")

        recommendations = recommend_by_mood(
            mood_text=mood,
            page=page,
            min_rating=float(min_rating) if min_rating else None,
            start_year=int(start_year) if start_year else None,
            end_year=int(end_year) if end_year else None,
            sort_by=sort_by
        )

    # -------- GET: pagination --------
    elif request.method == "GET" and "mood" in request.args:
        mood = request.args.get("mood")
        page = int(request.args.get("page", 1))

        recommendations = recommend_by_mood(
            mood_text=mood,
            page=page
        )

    # -------- Always render template --------
    return render_template(
        "index.html",
        recommendations=recommendations,
        mood=mood,
        page=page
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
