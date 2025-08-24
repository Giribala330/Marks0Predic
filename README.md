
# +2 Student Mark Checking Portal (with tiny ML)

This is a demo full-stack project:
- **Backend:** Python (Flask)
- **Frontend:** HTML + CSS + JS
- **Dataset:** 200 synthetic students (A–D sections, 50 each), saved as CSV and Excel
- **ML:** A tiny Decision Tree predicts a *comment label* from subject-wise marks. The final comment combines ML and a rule-based message.

## Quickstart

```bash
# 1) Create & activate a venv (recommended)
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the app
python app.py
# App runs on http://localhost:7860/
```

## Using the Portal
- Enter **Name**, **Section (A/B/C/D)**, and **ID (ID1001 ..)** exactly as shown in the dataset.
- You'll see marks for: Tamil/French, English, Maths, Physics, CS/Bio, Chemistry + Total, Percentage, Grade, and a combined **Comment**.

## Files
- `app.py` — Flask server
- `templates/index.html` — Frontend markup
- `static/style.css` — Styles (background image included)
- `static/script.js` — Client logic (fetch API & render result)
- `data_students.csv` / `data_students.xlsx` — Dataset (200 students)
- `model/comment_model.pkl` — Trained DecisionTreeClassifier
- `requirements.txt` — Python packages

> Background image credit: provided URL in the prompt.
