import pandas as pd
import joblib
import scipy.sparse as sp
from sklearn.metrics.pairwise import linear_kernel

# Load data and model artifacts
movies = pd.read_csv("movies_final_with_filters.csv")
vectorizer = joblib.load("tfidf_vectorizer.pkl")
tfidf_matrix = sp.load_npz("tfidf_matrix.npz")

def recommend_by_mood(
    mood_text,
    page=1,
    page_size=10,
    min_rating=None,
    start_year=None,
    end_year=None,
    sort_by="relevance"
):
    # 1️⃣ Vectorize user mood
    query_vec = vectorizer.transform([mood_text])

    # 2️⃣ Compute similarity
    similarities = linear_kernel(query_vec, tfidf_matrix).flatten()

    # 3️⃣ Attach similarity scores
    df = movies.copy()
    df["score"] = similarities

    # 4️⃣ Apply filters
    if min_rating is not None:
        df = df[df["vote_average"] >= min_rating]

    if start_year is not None:
        df = df[df["year"] >= start_year]

    if end_year is not None:
        df = df[df["year"] <= end_year]

    # 5️⃣ Sorting
    if sort_by == "popularity":
        df = df.sort_values("popularity", ascending=False)

    elif sort_by == "votes":
        df = df.sort_values("vote_count", ascending=False)

    else:
        df = df.sort_values("score", ascending=False)

    # 6️⃣ Pagination
    start = (page - 1) * page_size
    end = start + page_size

    return df.iloc[start:end][
        ["title", "year", "vote_average", "genres_clean"]
    ]
