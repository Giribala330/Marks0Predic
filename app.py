from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib
import os
from sklearn.tree import DecisionTreeClassifier
from main import app as application


app = Flask(__name__)

# Paths
DATA_PATH = os.path.join(os.path.dirname(__file__), "data_students.csv")
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "comment_model.pkl")

# Load dataset
df = pd.read_csv(DATA_PATH)

# === Train/retrain model function ===
def train_model():
    y = df["Percentage"].apply(lambda p: (
        "Outstanding" if p >= 90 else
        "Excellent" if p >= 80 else
        "Good" if p >= 70 else
        "Average" if p >= 60 else
        "Below Average" if p >= 50 else
        "Needs Improvement"
    ))
    X = df[["English","Maths","Physics","Chemistry","SecondLanguageMarks","StreamSubjectMarks"]]
    clf = DecisionTreeClassifier(max_depth=3, random_state=7).fit(X, y)
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(clf, MODEL_PATH)
    return clf

# === Load model safely ===
if os.path.exists(MODEL_PATH):
    try:
        clf = joblib.load(MODEL_PATH)
    except Exception as e:
        print("⚠️ Model incompatible, retraining...")
        clf = train_model()
else:
    print("ℹ️ Model not found, training new one...")
    clf = train_model()

# === Helper functions ===
def compute_grade(percentage: float):
    if percentage >= 90: return "A+"
    elif percentage >= 80: return "A"
    elif percentage >= 70: return "B"
    elif percentage >= 60: return "C"
    elif percentage >= 50: return "D"
    else: return "E"

def rule_comment(grade: str):
    mapping = {
        "A+": "Phenomenal performance—keep it up!",
        "A": "Excellent work with strong consistency.",
        "B": "Good job—aim for a bit more precision.",
        "C": "Decent effort—focus on weak areas to move up.",
        "D": "Needs more practice—plan a study schedule.",
        "E": "Significant improvement needed—seek help and revise basics."
    }
    return mapping.get(grade, "Keep learning!")

# === Routes ===
@app.route("/")
def index():
    return render_template("index.html")

@app.post("/check")
def check_marks():
    name = request.form.get("name","").strip()
    section = request.form.get("section","").strip().upper()
    student_id = request.form.get("idno","").strip().upper()

    # Look up student
    rec = df[(df["ID"].str.upper()==student_id) & (df["Section"].str.upper()==section)]
    if rec.empty:
        rec = df[(df["Name"].str.lower()==name.lower()) & (df["Section"].str.upper()==section)]
        if rec.empty:
            return jsonify({"status":"not_found","message":"Student not found. Check ID and Section."}), 404

    rec = rec.iloc[0].to_dict()

    # Build response
    subjects = {
        "Tamil/French": int(rec["SecondLanguageMarks"]),
        "English": int(rec["English"]),
        "Maths": int(rec["Maths"]),
        "Physics": int(rec["Physics"]),
        "Chemistry": int(rec["Chemistry"]),
        "CS/Bio": int(rec["StreamSubjectMarks"])
    }

    total = int(rec["Total"])
    percentage = float(rec["Percentage"])
    grade = str(rec["Grade"])

    # Predict ML comment
    X = [[subjects["English"], subjects["Maths"], subjects["Physics"], subjects["Chemistry"], subjects["Tamil/French"], subjects["CS/Bio"]]]
    ml_comment = clf.predict(X)[0]
    rule_based = rule_comment(grade)
    comment = f"ML: {ml_comment} | Rule: {rule_based}"

    return jsonify({
        "status":"ok",
        "student":{"id":rec["ID"],"name":rec["Name"],"section":rec["Section"],
                   "second_language":rec["SecondLanguage"],"stream":rec["Stream"]},
        "marks":subjects,
        "total":total,
        "percentage":percentage,
        "grade":grade,
        "comment":comment
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860, debug=True)
