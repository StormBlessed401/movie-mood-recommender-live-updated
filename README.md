🎬 Movie Mood Recommender

A full-stack machine learning web application that recommends movies based on a user’s mood using Natural Language Processing (TF-IDF) and cosine similarity, built with Flask and deployed as a live web app.

🔍 Overview

Choosing a movie often depends more on how you feel than on genre alone.
This project allows users to:

Enter a free-text mood (e.g. “feel good family comedy”, “dark psychological thriller”)

Get context-aware movie recommendations

Optionally filter results by rating and release year

Browse recommendations with pagination

Interact through a simple, clean web interface

The application combines ML-driven similarity with user-controlled filters, similar to real-world recommendation systems.

🧠 How It Works (Conceptually)

Text Understanding

Movie metadata (title, overview, genres, keywords) is combined into a single text field.

TF-IDF converts this text into numerical vectors.

Similarity Matching

A user’s mood is vectorized using the same TF-IDF model.

Cosine similarity ranks all movies by relevance to the mood.

Filtering & Pagination

Results are filtered by optional constraints (rating, year).

Movies are returned in ranked pages (top-N per page).

Web Interface

Flask handles routing and server-side rendering.

HTML + CSS + JavaScript provide a simple, responsive UI.

🧰 Tech Stack
Backend & ML

Python

Flask

Pandas

Scikit-learn (TF-IDF, cosine similarity)

SciPy

Joblib

Frontend

HTML (Jinja templates)

CSS

Vanilla JavaScript

Deployment

GitHub

Render (cloud deployment)

📁 Project Structure
Movie-Recommendation-App/
│
├── app.py                  # Flask application
├── recommender.py          # ML recommendation logic
├── movies_final_with_year.csv
├── tfidf_vectorizer.pkl
├── tfidf_matrix.npz
│
├── templates/
│   └── index.html          # Frontend HTML (Jinja)
│
├── static/
│   └── style.css           # CSS styling
│
├── requirements.txt
└── README.md

⚙️ Key Features

✅ Mood-based movie recommendations

✅ TF-IDF + cosine similarity NLP pipeline

✅ Rating and year filters

✅ Pagination (“Next page” results)

✅ Clean, minimal UI

✅ Fully deployable Flask app

🚀 Running Locally
1️⃣ Clone the repository
git clone https://github.com/your-username/movie-mood-recommender.git
cd movie-mood-recommender

2️⃣ Create & activate environment
conda create -n moodenv python=3.9
conda activate moodenv

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run the app
python app.py


Open in browser:

http://127.0.0.1:5000

🌐 Live Demo

👉 Live App: (add your Render URL here)
Example:

https://movie-mood-recommender.onrender.com


⚠️ Note: On free hosting, the app may take ~30 seconds to wake up after inactivity.

📊 Dataset

Movie metadata sourced from a public movie dataset

Preprocessed and cleaned for:

missing values

structured JSON fields (genres, keywords)

text normalization

Final dataset contains only ML-relevant and filter-relevant columns

🧪 Model Choice & Rationale

TF-IDF chosen for:

interpretability

speed

suitability for content-based recommendation

Filters applied after similarity scoring to preserve ranking integrity

The architecture allows easy future upgrades to:

Sentence-BERT embeddings

Hybrid scoring (similarity + rating)

User personalization

🔮 Future Improvements will take place
