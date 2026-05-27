"""
Generate PROJECT_REPORT.pdf from project documentation.
Run: python docs/generate_pdf.py
"""

from pathlib import Path

from fpdf import FPDF

DOCS_DIR = Path(__file__).parent
OUTPUT_PDF = DOCS_DIR / "PROJECT_REPORT.pdf"


class ReportPDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Helvetica", "I", 8)
            self.set_text_color(100, 100, 100)
            self.cell(0, 8, "Netflix Data Analysis Project - Study Guide", align="C")
            self.ln(12)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

    def chapter_title(self, title: str):
        self.set_font("Helvetica", "B", 14)
        self.set_text_color(229, 9, 20)
        self.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(0, 0, 0)
        self.ln(2)

    def section_title(self, title: str):
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(40, 40, 40)
        self.cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(0, 0, 0)

    def body_text(self, text: str):
        self.set_font("Helvetica", "", 10)
        self.multi_cell(0, 5.5, text)
        self.ln(2)

    def bullet(self, text: str):
        self.set_font("Helvetica", "", 10)
        self.multi_cell(0, 5.5, f"  -  {text}")
        self.ln(1)


def build_pdf():
    pdf = ReportPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()

    # Title page
    pdf.set_font("Helvetica", "B", 28)
    pdf.set_text_color(229, 9, 20)
    pdf.ln(40)
    pdf.cell(0, 12, "Netflix Data Analysis", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, "Project Report & Interview Guide", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(15)
    pdf.set_font("Helvetica", "", 12)
    pdf.set_text_color(80, 80, 80)
    pdf.multi_cell(
        0,
        7,
        "Complete documentation: problem statement, technologies, "
        "architecture, data pipeline, website explanation, how to detect "
        "data changes, and interview Q&A.",
        align="C",
    )
    pdf.ln(20)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 6, "Tech: Python | Pandas | NumPy | Matplotlib | Flask | Chart.js", align="C")
    pdf.add_page()

    sections = [
        (
            "1. Executive Summary",
            [
                "This project analyzes Netflix catalog data (~7,800 titles) to find patterns in "
                "genres, ratings, release years, countries, and content types.",
                "PART A - Data Analysis: Clean raw CSV, run EDA, generate PNG charts and text insights.",
                "PART B - Website: Flask web app so anyone can view dashboards and search titles in Chrome.",
                "ONE-LINE FOR INTERVIEWS: I built an end-to-end analytics project that cleans Netflix "
                "data, extracts insights, and serves them through an interactive Flask dashboard.",
            ],
        ),
        (
            "2. Problem Statement",
            [
                "BUSINESS CONTEXT: Netflix has thousands of titles. Raw CSV does not answer: "
                "movies vs TV ratio? top genres? growth by year? dominant ratings?",
                "CHALLENGES: (1) Messy data - missing directors, mixed duration formats. "
                "(2) No easy view - 7000+ rows hard in Excel. (3) Hidden patterns need aggregation. "
                "(4) Notebooks not ideal for managers or live demos.",
                "SOLUTION: Clean data -> Analyze trends -> Generate insights -> Publish website.",
            ],
        ),
        (
            "3. Why We Built the Website",
            [
                "Portfolio: Recruiters open browser demo instead of only reading .ipynb files.",
                "UX: Search/filter titles, interactive Chart.js graphs, mobile-friendly dark UI.",
                "Architecture: Analysis (netflix_analysis.py) separate from presentation (app.py).",
                "Reusability: Same cleaned CSV powers notebook, PNGs, and live API.",
                "Skill proof: Shows EDA -> API -> Frontend pipeline, not just static plots.",
            ],
        ),
        (
            "4. Dataset Used",
            [
                "File: data/netflix_titles.csv | Source: Public Netflix Titles (Kaggle/TidyTuesday)",
                "Columns: show_id, type, title, director, cast, country, date_added, release_year, "
                "rating, duration, listed_in (genres), description.",
                "Size: ~7,787 rows after cleaning invalid release years.",
            ],
        ),
        (
            "5. Technologies Used (What & Why)",
            [
                "Python - main language for data + web backend.",
                "Pandas - load, clean, filter, groupby on tabular data.",
                "NumPy - numeric operations with Pandas.",
                "Matplotlib + Seaborn - static PNG charts for reports.",
                "Flask - lightweight web server and REST API.",
                "HTML/CSS - page layout, Netflix-style dark theme.",
                "JavaScript - search, pagination, fetch API from browser.",
                "Chart.js - interactive dashboard charts.",
                "Jinja2 (Flask) - inject Python stats into HTML templates.",
                "Jupyter Notebook - optional step-by-step learning.",
            ],
        ),
        (
            "6. Project Architecture",
            [
                "FLOW: netflix_titles.csv -> netflix_analysis.py -> outputs/ (cleaned CSV, PNGs, insights)",
                "Then: web_data.py reads cleaned CSV -> app.py Flask routes -> templates + static JS",
                "Browser at http://127.0.0.1:5000 displays Home, Dashboard, Insights, Explore pages.",
                "KEY FILES: app.py (Flask), src/netflix_analysis.py (EDA), src/web_data.py (API data), "
                "templates/*.html, static/js/dashboard.js, static/js/explore.js.",
            ],
        ),
        (
            "7. Data Cleaning Steps",
            [
                "1. Lowercase all column names for consistency.",
                "2. Parse date_added to datetime; create year_added, month_added.",
                "3. Extract duration_minutes where duration contains 'min'.",
                "4. Extract duration_seasons where duration contains 'Season'.",
                "5. primary_country = first country when multiple listed.",
                "6. Fill missing director/cast/country/rating with 'Unknown'.",
                "7. Filter release_year between 1920 and 2025.",
                "Output saved to outputs/netflix_cleaned.csv for the website.",
            ],
        ),
        (
            "8. Analysis & Key Findings",
            [
                "Content mix: ~69.1% Movies (5,377) vs ~30.9% TV Shows (2,410).",
                "Top genre: International Movies leads the catalog.",
                "Recency: ~70% of titles released in 2015 or later.",
                "Top rating: TV-MA is most common.",
                "Geography: United States ~37% of primary country.",
                "Growth peak: 2,136 titles added in 2019.",
                "Movies: average length ~99 minutes.",
                "Mature content: ~70.1% rated TV-MA, R, or TV-14.",
            ],
        ),
        (
            "9. Website Pages",
            [
                "HOME (/): KPI stats, project overview, preview of static chart PNGs.",
                "DASHBOARD (/dashboard): 8 interactive Chart.js charts + static matplotlib gallery.",
                "INSIGHTS (/insights): 8 auto-generated insights + strategic takeaways.",
                "EXPLORE (/explore): Search title/director/cast; filter type, rating, country; pagination.",
            ],
        ),
        (
            "10. API Endpoints",
            [
                "GET /api/stats - KPI numbers for home page.",
                "GET /api/charts - JSON for all Chart.js visualizations.",
                "GET /api/insights - list of insight strings.",
                "GET /api/titles?q=&type=&rating=&country=&page= - search with pagination.",
                "GET /api/filters - dropdown options for Explore page.",
                "Flow: Browser fetch() -> Flask -> Pandas aggregation -> JSON -> Chart.js render.",
            ],
        ),
        (
            "11. How to Know If Data Changed (IMPORTANT)",
            [
                "STEP 1: Replace data/netflix_titles.csv with new file (same columns).",
                "STEP 2: Run: python src/netflix_analysis.py (regenerates cleaned CSV, PNGs, insights).",
                "STEP 3: Restart website: python app.py (Flask caches data on startup).",
                "SIGNS DATA CHANGED: Different total titles on home page; new insights text; "
                "different chart shapes; new/removed titles in Explore; newer file date on "
                "outputs/netflix_cleaned.csv.",
                "VERIFY: python -c \"import pandas as pd; print(len(pd.read_csv('data/netflix_titles.csv')))\"",
                "NOTE: Website does NOT auto-watch files. You must re-run analysis AND restart Flask.",
            ],
        ),
        (
            "12. How to Run the Project",
            [
                "cd to project folder: npro",
                "pip install -r requirements.txt",
                "python src/netflix_analysis.py  (generates outputs)",
                "python app.py  (starts server)",
                "Open Chrome: http://127.0.0.1:5000",
                "Stop server: Ctrl+C in terminal.",
            ],
        ),
    ]

    for title, paragraphs in sections:
        pdf.chapter_title(title)
        for p in paragraphs:
            pdf.body_text(p)
        pdf.ln(3)

    pdf.add_page()
    pdf.chapter_title("13. Interview Questions & Answers")

    qa = [
        (
            "Q: Tell me about your project in 30 seconds.",
            "A: I analyzed Netflix catalog data with Python/Pandas, cleaned messy fields, "
            "found trends in genres and ratings, and built a Flask dashboard with interactive "
            "charts and title search.",
        ),
        (
            "Q: What was the problem statement?",
            "A: Raw data was hard to explore and did not show business trends. I cleaned it, "
            "performed EDA, and built a web app for non-technical users.",
        ),
        (
            "Q: Why Flask not Django?",
            "A: Flask is lightweight for a small dashboard with few pages. Django is heavier "
            "and unnecessary here.",
        ),
        (
            "Q: What is EDA?",
            "A: Exploratory Data Analysis - understanding data via stats and charts before ML. "
            "We used counts and groupby, not prediction models.",
        ),
        (
            "Q: How handle missing values?",
            "A: Filled categories with 'Unknown', coerced bad dates, filtered invalid years.",
        ),
        (
            "Q: How extract duration from text?",
            "A: Regex (\\d+) on duration column; keep values only for 'min' or 'Season' rows.",
        ),
        (
            "Q: Notebook vs website?",
            "A: Notebook for analysis workflow; website serves cleaned data via APIs to browser.",
        ),
        (
            "Q: What does /api/charts do?",
            "A: Pandas aggregates data to JSON; Chart.js draws interactive graphs in browser.",
        ),
        (
            "Q: How know data changed?",
            "A: Re-run netflix_analysis.py, check CSV row count and modified date, restart Flask, "
            "compare home page stats.",
        ),
        (
            "Q: Is this machine learning?",
            "A: No - descriptive analytics / BI. No model training or prediction.",
        ),
        (
            "Q: What is Pandas groupby?",
            "A: Split data into groups (e.g. year + type), aggregate (count), combine results.",
        ),
        (
            "Q: Static vs interactive charts?",
            "A: Matplotlib PNGs for reports; Chart.js uses live JSON from Flask for dashboard.",
        ),
        (
            "Q: What is lru_cache in web_data.py?",
            "A: Caches dataframe in memory so every API call does not re-read CSV from disk.",
        ),
        (
            "Q: What would you improve?",
            "A: PostgreSQL database, auto-refresh on upload, cloud deploy (Render/AWS), "
            "recommendation ML model.",
        ),
    ]

    for q, a in qa:
        pdf.section_title(q)
        pdf.body_text(a)
        pdf.ln(2)

    pdf.add_page()
    pdf.chapter_title("14. Key Metrics to Memorize")
    metrics = [
        "Total titles: 7,787",
        "Movies: 5,377 (69.1%) | TV Shows: 2,410 (30.9%)",
        "Top rating: TV-MA",
        "Titles from 2015+: 70%",
        "Peak catalog growth: 2019 (2,136 titles added)",
        "Average movie length: 99 minutes",
        "US content (primary country): ~37%",
        "Mature-rated (TV-MA, R, TV-14): ~70.1%",
    ]
    for m in metrics:
        pdf.bullet(m)

    pdf.ln(5)
    pdf.chapter_title("15. Conclusion")
    pdf.body_text(
        "You built a complete data pipeline: ingest, clean, analyze, visualize, and present "
        "via a website. For interviews: explain problem, tools, cleaning, findings, demo in Chrome, "
        "and future improvements. Study this PDF and practice explaining each section aloud."
    )

    pdf.output(OUTPUT_PDF)
    print(f"PDF created: {OUTPUT_PDF.resolve()}")
    return OUTPUT_PDF


if __name__ == "__main__":
    build_pdf()
