# SkillMap AI — Career Intelligence System

A local, Python-based prototype that helps students compare their self-rated skills with a selected career path, estimate a weighted readiness score, identify skill gaps, view a learning roadmap, save assessments locally, and export a report.

## Run on Windows
1. Install Python 3.10 or newer from https://www.python.org/downloads/ (tick **Add Python to PATH** during setup).
2. Extract this folder from the ZIP.
3. Open the extracted `SkillMap_AI_Project` folder.
4. Double-click `START_SKILLMAP.bat`.
5. The first launch installs the listed Python packages; internet is needed only for this initial installation. Streamlit opens the app in your browser.
6. If it does not open automatically, visit `http://localhost:8501`.

## Manual run
Open Command Prompt in this folder and run:
```bat
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

## Project structure
- `app.py` — Streamlit user interface and application workflow
- `logic.py` — isolated scoring and roadmap logic
- `tests/test_logic.py` — automated logic tests
- `data/` — local SQLite database is created here when a profile is saved
- `docs/` — synopsis and project report
- `presentation/` — presentation slides
- `requirements.txt` — dependencies
- `START_SKILLMAP.bat` — Windows launcher

## How the score works
Skill levels map to numeric values: Not started 0, Beginner 25, Basic 45, Intermediate 70, Advanced 90. Each career has a predefined set of skill weights that add up to 1.0.

`Readiness Score = Σ (Skill Score × Career Weight)`

The result is an educational estimate based on self-reported levels and a transparent rule-based model. It is not a validated psychometric assessment, a recruitment decision, or a guarantee of employment.

## Test
```bat
py -m pip install pytest
py -m pytest -q
```

## Offline presentation
For the most reliable demonstration, install dependencies and run the app once on the laptop before the presentation. The app's scoring and saved data work locally. Keep the complete extracted folder on the pendrive, not only `app.py`. If presenting on another computer, that computer needs Python and dependencies installed; a ZIP/pendrive does not automatically include the Python runtime.

## Suggested demo
1. Open Career Analyzer.
2. Enter a sample name and select BSc Computer Science.
3. Select Data Scientist.
4. Set Python=Basic, Statistics=Beginner, Mathematics=Intermediate, SQL=Beginner, Data Analysis=Basic, Machine Learning=Not started.
5. Click Analyze.
6. Explain the score, chart, skill gaps and first actions.
7. Save the assessment, open Saved Profiles and download the JSON report.
8. Open Learning Roadmap and Project Ideas.
