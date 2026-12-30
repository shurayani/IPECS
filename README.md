# IPECS: Integrated Personal Expense Categorization System

IPECS is a web application that helps university students track their spending from receipts. The user takes a photo of a receipt, and IPECS reads the merchant, date, total and every purchased item, then puts **each item** into a spending category. A single receipt from a hypermarket or a petrol station can therefore be split into Groceries, F&B, Health and other categories instead of being forced into one.

IPECS also tracks monthly budgets, produces spending reports, flags unusual spending and forecasts next month's spending. It works offline on a laptop, and it synchronizes with the cloud so that the same account can be used on a phone.

> Final Year Project (FYP2), Bachelor of Computer Science (Data Science) with Honors, Universiti Malaysia Sabah.
> Nurshurayani binti Samsudin (BI23110065)

**Live version:** https://YOUR-APP.onrender.com (replace with your Render link). The free server sleeps after 15 minutes without visitors, so the first visit can take about a minute.

## Features

| Module | What it does |
|---|---|
| 1. User Account | Register, log in, edit profile, change password, deactivate account. Separate user and admin roles. |
| 2. Receipt | Scan a receipt with the camera or upload a photo. Gemini extracts the merchant, date, total and items. A Manual Data Form is always available. |
| 3. Transaction | Transaction history, edit and delete, split bills with friends, recurring bill reminders. |
| 4. Category | Eight standard categories plus the user's own categories. |
| 5. Budget | Monthly budget per category, spending pace, safe amount per day and a warning before going over budget. |
| 6. Spending Report | Monthly report with charts, downloadable as a PDF. |
| 7. Anomaly Alert | Flags unusual transactions with the Z-score method per category (\|Z\| > 2.0 by default, needs at least 5 transactions). |
| 8. Spending Forecast | Forecasts next month's spending per category with Prophet (80% interval), needs at least 3 complete months. |
| Admin Panel | Manage accounts, check that scanning and sync work, set the anomaly threshold, manage standard categories and retrain the classifier. The admin never sees users' transactions. |

Other features:
* English and Bahasa Melayu interface
* Offline-first: SQLite on the device, synchronized in the background with Supabase when online
* Installable on a phone as a web app (PWA)

## How categorization works

1. **Gemini** reads the receipt photo and returns the merchant, date, total and items as JSON, with a suggested category for each item.
2. An **item classifier** (TF-IDF + Multinomial Naïve Bayes) checks each item name and is combined with Gemini's suggestion.
3. A **merchant classifier** (TF-IDF + Multinomial Naïve Bayes) is used when the items cannot be read.
4. When a user corrects a category, the correction is saved and can be used by the admin to retrain the classifiers.

Receipt scanning needs an internet connection. Everything else (manual entry, budgets, reports, alerts and forecasts) works offline.

## Results

Evaluated on **85 real Malaysian receipts (260 items)** that were labeled by hand.

| Measure | Result |
|---|---|
| Item extraction | Precision 0.963, recall 1.000, F1 0.981 |
| Merchant / date / total correct | 98.8% / 92.9% / 97.6% |
| Item category accuracy (Gemini only) | 78.1% (weighted F1 0.793) |
| Item category accuracy (Naïve Bayes only) | 71.9% (weighted F1 0.713) |
| Item category accuracy (Combined) | **79.6%** (weighted F1 0.801) |
| User acceptance test | 41 students, 92.8% of tasks completed |
| System Usability Scale | **73.4** (target 70) |

The evaluation script is `tools/evaluate_gemini.py`, and the results are in `evaluation_results/`.

## Tech stack

Python, Streamlit, SQLite, Supabase (PostgreSQL), Google Gemini, scikit-learn, Prophet, OpenCV, Plotly, ReportLab, hosted on Render.

## Run it on your computer

Requirements: Python 3.10 to 3.12.

```bash
git clone https://github.com/shurayani/FYP2.git
cd FYP2
```

Then run **one** of these:

* Windows: `setup_windows.bat`
* macOS or Linux: `./setup_mac_linux.sh`

The setup script creates a virtual environment, installs the requirements, trains the classifier and opens IPECS at http://localhost:8501.

Next time, activate the environment and start the app:

```bash
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS or Linux
streamlit run app.py
```

Optional demo data: `python scripts/seed_demo_data.py`, then log in as **demo / demo123**.

### Optional online services

Copy `.env.example` to `.env` and fill in what you need. Without these keys IPECS still runs offline with the Manual Data Form.

| Variable | Used for |
|---|---|
| `GEMINI_API_KEY` | Receipt scanning and spending insights ([get a key](https://aistudio.google.com/apikey)) |
| `SUPABASE_URL`, `SUPABASE_KEY` | Cloud synchronization. Run `supabase_schema.sql` once in the Supabase SQL editor, then the `supabase_patch_*.sql` files. |
| `ADMIN_PASSWORD` | Password of the built-in `admin` account. Change it before use. |

Never commit your `.env` file. It is already listed in `.gitignore`.

## Deploy on Render

The repository includes `render.yaml`. On Render, choose **New → Blueprint**, select this repository and enter `GEMINI_API_KEY`, `SUPABASE_URL` and `SUPABASE_KEY` when asked. Every push to `main` redeploys the app. Step-by-step notes (in Malay) are in `RENDER_DEPLOY.md`.

## Project structure

```
app.py                 dashboard and page navigation
views/                 one page per module (Account, Receipts, Transactions, Categories,
                       Budget, Reports, Anomaly Alerts, Forecast, Admin Panel)
src/                   logic: database, sync, receipt extraction, classifiers,
                       analytics, forecast, split bills, recurring bills, PDF report
utils/                 Gemini helper, translations (EN/BM), settings, UI helpers
training/              training data and scripts for the two classifiers
tools/                 evaluation script and the hand-labeled ground truth
tests/                 automated tests
supabase_*.sql         cloud database schema and patches
desktop/               optional Windows desktop build
```

## Tests

```bash
python -m pytest -q tests
```

## Author

Nurshurayani binti Samsudin, Faculty of Computing and Informatics, Universiti Malaysia Sabah, 2026.
