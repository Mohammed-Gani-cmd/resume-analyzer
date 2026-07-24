# AI Resume Analyzer

A simple Streamlit app that compares a resume against a job description and scores how well they match based on shared skill keywords.

## How it works

1. Upload a resume as a PDF.
2. Paste in a job description.
3. The app extracts text from the resume, scans both texts for known skill keywords, and shows:
   - A **match score** (percentage of job skills found in the resume)
   - **Matched skills** present in both
   - **Missing skills** present in the job description but not the resume

## Tech stack

- [Streamlit](https://streamlit.io/) — web UI
- [pdfplumber](https://github.com/jsvine/pdfplumber) — PDF text extraction
- Plain Python keyword matching (no ML model involved yet)

## Project structure

```
.
├── app.py             # Streamlit UI and app logic
├── resume_parser.py    # Extracts text from an uploaded PDF resume
├── job_matcher.py       # Matches extracted text against the skills list
├── skills.py            # List of recognized skill keywords
└── requirements.txt     # Python dependencies
```

## Getting started

### Prerequisites

- Python 3.9+

### Installation

```bash
git clone https://github.com/Mohammed-Gani-cmd/resume-analyzer.git
cd resume-analyzer
pip install streamlit pdfplumber
```

> **Note:** `requirements.txt` currently contains a full environment export rather than a minimal dependency list. The app itself only needs `streamlit` and `pdfplumber` — installing those two is enough to run it. Trimming `requirements.txt` down to just these is recommended for anyone forking the project.

### Run the app

```bash
streamlit run app.py
```

Then open the local URL Streamlit prints (usually `http://localhost:8501`) in your browser.

## Usage

1. Launch the app.
2. Upload a resume in PDF format.
3. Paste the target job description into the text area.
4. View your match score along with matched and missing skills.

## Skill keywords

Matching is currently based on a fixed list defined in `skills.py`:

```
python, java, sql, html, css, javascript, machine learning, data analysis, git, flask
```

Add or edit keywords in `skills.py` to customize what the analyzer looks for.

## Roadmap ideas

- [ ] Expand the skills list or load it from a config file
- [ ] Support more resume formats (DOCX, TXT)
- [ ] Use NLP (e.g., spaCy) for smarter skill and phrase matching instead of exact keyword lookup
- [ ] Persist/export results (CSV, PDF report)
- [ ] Clean up `requirements.txt` to only the packages actually used

## License

No license file is currently included — add one (e.g., MIT) if you intend for others to reuse this code.
