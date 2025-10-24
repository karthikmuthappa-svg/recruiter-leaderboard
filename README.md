# Recruiter Leaderboard (Streamlit)

This package contains a Streamlit app that builds a live leaderboard from a Google Sheets CSV (published via *File → Share → Publish to web* in CSV format).

## Files
- `app.py` — Streamlit app (edit `CSV_URL` or add it to Streamlit Secrets as `CSV_URL`).
- `requirements.txt` — Python dependencies.
- `sample_data.csv` — your recruiter data (CSV) taken from the uploaded Excel file.
- `README.md` — this file.

## How to use
1. Upload `sample_data.csv` to Google Sheets (or open it directly) and then **File → Share → Publish to web** → choose CSV output and copy the published CSV URL.
2. Replace the `CSV_URL` in `app.py` with the published CSV URL, or add it to Streamlit Secrets: `CSV_URL="https://docs.google.com/.../pub?output=csv"`.
3. (Optional) Adjust `REFRESH_SECONDS` in `app.py`.
4. Deploy on Streamlit Cloud:
   - Create a GitHub repo and push these files.
   - On https://share.streamlit.io, create a new app pointing to the repo and `app.py`.

## Notes on privacy
- If your Google Sheet is private (not published), you'll need to configure authentication for Streamlit to access it (service account). Reach out if you want that flow.

---

Detected columns from your data:

[
  "Recruiter",
  "Target",
  "Achieved",
  "Achievement %",
  "Performance"
]

Preview of first 10 rows:

Recruiter,Target,Achieved,Achievement %,Performance
Gazala Rashid,6,6,1.0,
Ajay Bora,8,7,0.875,
Jayamma,8,7,0.875,
Adarsh,8,6,0.75,
Kalaiarasan,6,4,0.6666666667,
Stephan S,8,5,0.625,
Fatiha Banu,8,4,0.5,
Sreenath ,6,3,0.5,
Dackson Dominic,6,3,0.5,
Amal Anoop,6,3,0.5,

