from flask import Flask, render_template, request
import joblib
import os

app = Flask(__name__)

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load vectorizer & models
vectorizer = joblib.load(os.path.join(BASE_DIR, "models", "tfidf_vectorizer.pkl"))
nb_model = joblib.load(os.path.join(BASE_DIR, "models", "naive_bayes_model.pkl"))
rf_model = joblib.load(os.path.join(BASE_DIR, "models", "random_forest_model.pkl"))
lr_model = joblib.load(os.path.join(BASE_DIR, "models", "logistic_regression_model.pkl"))


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/form")
def form():
    return render_template("form.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/predict", methods=["POST"])
def predict():
    message = request.form["message"]

    # Transform input using vectorizer
    vector_input = vectorizer.transform([message])

    # Predictions
    nb_pred = nb_model.predict(vector_input)[0]
    rf_pred = rf_model.predict(vector_input)[0]
    lr_pred = lr_model.predict(vector_input)[0]

    results = {
        "Naive Bayes": "Spam" if nb_pred == 1 else "Not Spam",
        "Random Forest": "Spam" if rf_pred == 1 else "Not Spam",
        "Logistic Regression": "Spam" if lr_pred == 1 else "Not Spam",
    }

    # Majority vote
    spam_votes = list(results.values()).count("Spam")
    total_models = len(results)

    final_verdict = "Spam" if spam_votes > total_models / 2 else "Not Spam"
    results["Final Result"] = final_verdict

    return render_template("result.html", result=results)


if __name__ == "__main__":
    app.run(debug=True, port=5050)
from flask import Flask, render_template, request
import joblib
import os

app = Flask(__name__)

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load vectorizer & models
vectorizer = joblib.load(os.path.join(BASE_DIR, "models", "tfidf_vectorizer.pkl"))
nb_model = joblib.load(os.path.join(BASE_DIR, "models", "naive_bayes_model.pkl"))
rf_model = joblib.load(os.path.join(BASE_DIR, "models", "random_forest_model.pkl"))
lr_model = joblib.load(os.path.join(BASE_DIR, "models", "logistic_regression_model.pkl"))


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/form")
def form():
    return render_template("form.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/predict", methods=["POST"])
def predict():
    message = request.form["message"]

    # Transform input using vectorizer
    vector_input = vectorizer.transform([message])

    # Predictions
    nb_pred = nb_model.predict(vector_input)[0]
    rf_pred = rf_model.predict(vector_input)[0]
    lr_pred = lr_model.predict(vector_input)[0]

    results = {
        "Naive Bayes": "Spam" if nb_pred == 1 else "Not Spam",
        "Random Forest": "Spam" if rf_pred == 1 else "Not Spam",
        "Logistic Regression": "Spam" if lr_pred == 1 else "Not Spam",
    }

    # Majority vote
    spam_votes = list(results.values()).count("Spam")
    total_models = len(results)

    final_verdict = "Spam" if spam_votes > total_models / 2 else "Not Spam"
    results["Final Result"] = final_verdict

    return render_template("result.html", result=results)


if __name__ == "__main__":
    app.run(debug=True, port=5050)
