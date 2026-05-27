# Netflix Data Analysis Project — Complete Study & Interview Guide

**Author:** Your Name  
**Project Type:** Data Analysis + Interactive Web Dashboard  
**Dataset:** Netflix Titles (~7,800 records)  
**Tech Stack:** Python, Pandas, NumPy, Matplotlib, Seaborn, Flask, HTML/CSS, JavaScript, Chart.js

---

## 1. Executive Summary

This project analyzes Netflix’s content catalog to discover patterns in **genres, ratings, release years, countries, and content types** (Movies vs TV Shows). It has two parts:

1. **Data Analysis (Backend)** — Cleans raw data, runs EDA, generates charts and insights using Python.
2. **Website (Frontend)** — Presents results in a browser so anyone can explore dashboards, insights, and search titles without running code.

**In one line for interviews:**  
*“I built an end-to-end data analytics project that cleans Netflix catalog data, extracts business insights, and serves them through an interactive Flask web dashboard.”*

---

## 2. Problem Statement

### Business context
Netflix has thousands of titles across countries, genres, and ratings. Raw data alone does not answer questions like:

- Are we adding more **movies** or **TV shows**?
- Which **genres** dominate the catalog?
- Which **countries** produce the most content?
- When did catalog **growth peak**?
- What **rating** (TV-MA, PG-13, etc.) is most common?

### The problem
| Challenge | Why it matters |
|-----------|----------------|
| Messy raw data | Missing directors, inconsistent dates, mixed duration formats (“90 min” vs “2 Seasons”) |
| No single view | Stakeholders cannot easily explore 7,000+ rows in Excel |
| Hidden patterns | Trends in genres/years/ratings need aggregation and visualization |
| Hard to share | Jupyter notebooks are great for analysts, not for managers or interview demos |

### What this project solves
1. **Cleans** the dataset into analysis-ready form.
2. **Analyzes** trends statistically and visually.
3. **Delivers insights** in plain English (e.g., “69% of catalog is Movies”).
4. **Publishes a website** so results are accessible in Chrome without coding.

---

## 3. Why We Built the Website (Not Only a Notebook)

| Reason | Explanation |
|--------|-------------|
| **Portfolio visibility** | Recruiters can open a URL-style demo (localhost) instead of reading `.ipynb` files |
| **User experience** | Search/filter titles, interactive charts, mobile-friendly UI |
| **Separation of concerns** | Analysis logic (`netflix_analysis.py`) is separate from presentation (`app.py`, templates) |
| **Reusability** | Same cleaned data powers notebook, static PNGs, and live API |
| **Real-world skill** | Shows you can go from **EDA → API → Frontend**, not just plots in a notebook |

The notebook (`netflix_analysis.ipynb`) is for **learning and experimentation**.  
The website is for **presentation and exploration**.

---

## 4. Dataset — What Data We Used

**File:** `data/netflix_titles.csv`  
**Source:** Public Netflix Titles dataset (Kaggle / TidyTuesday)  
**Size:** ~7,787 rows, 12 columns

| Column | Description | Example |
|--------|-------------|---------|
| show_id | Unique ID | s1 |
| type | Movie or TV Show | Movie |
| title | Name | Stranger Things |
| director | Director(s) | (often missing) |
| cast | Actors | ... |
| country | Production country(ies) | United States, India |
| date_added | When added to Netflix | September 25, 2020 |
| release_year | Original release year | 2016 |
| rating | Content rating | TV-MA |
| duration | 90 min or 2 Seasons | 90 min |
| listed_in | Genres (comma-separated) | Dramas, International |
| description | Plot summary | ... |

---

## 5. Technologies Used — What & Why

### Python & Data Science
| Tool | Role | Why we chose it |
|------|------|-----------------|
| **Python** | Main language | Industry standard for data projects |
| **Pandas** | Load, clean, filter, group data | Best for tabular data (like Excel but programmable) |
| **NumPy** | Numeric operations | Fast math; works with Pandas |
| **Matplotlib** | Static charts (PNG) | Reliable export for reports |
| **Seaborn** | Better-looking statistical plots | Built on Matplotlib, less boilerplate |

### Web Application
| Tool | Role | Why we chose it |
|------|------|-----------------|
| **Flask** | Web server & API | Lightweight, easy to learn, perfect for small dashboards |
| **HTML/CSS** | Page structure & Netflix-style UI | Full control over design |
| **JavaScript** | Search, pagination, fetch API data | Dynamic behavior in browser |
| **Chart.js** | Interactive charts in Dashboard | Smooth, responsive charts without heavy frameworks |
| **Jinja2** | HTML templates (comes with Flask) | Inject Python data into HTML pages |

### Optional
| Tool | Role |
|------|------|
| **Jupyter Notebook** | Step-by-step learning and demos |

---

## 6. Project Architecture (How Everything Connects)

```
┌─────────────────────────────────────────────────────────────────┐
│                     data/netflix_titles.csv                      │
│                         (RAW DATA)                             │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│              src/netflix_analysis.py                             │
│   • load_data()  • clean_data()  • plots  • generate_insights() │
└────────────────────────────┬────────────────────────────────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
     outputs/*.png   netflix_cleaned.csv   insights_report.txt
              │              │              │
              └──────────────┼──────────────┘
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    src/web_data.py                               │
│   get_dataframe() • get_chart_data() • search_titles()          │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                         app.py (Flask)                           │
│   Routes: /  /dashboard  /insights  /explore  /api/*            │
└────────────────────────────┬────────────────────────────────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
        templates/      static/css      static/js
        (HTML pages)    (styling)      (charts, search)
                             │
                             ▼
                    Browser (Google Chrome)
                    http://127.0.0.1:5000
```

---

## 7. Data Cleaning — Step by Step (Interview Gold)

**Function:** `clean_data()` in `src/netflix_analysis.py`

| Step | What we do | Why |
|------|------------|-----|
| 1 | Lowercase column names | Consistency (`Release_Year` → `release_year`) |
| 2 | Parse `date_added` to datetime | Enables year/month analysis |
| 3 | Extract `duration_minutes` for movies | “90 min” → 90 |
| 4 | Extract `duration_seasons` for TV | “2 Seasons” → 2 |
| 5 | `primary_country` = first country in list | “US, India” → United States |
| 6 | Fill missing director/cast/country/rating with `"Unknown"` | Avoid crashes; track missingness |
| 7 | Filter `release_year` between 1920–2025 | Remove invalid years |

**After cleaning:** `outputs/netflix_cleaned.csv` is saved for the website.

---

## 8. Analysis Performed

| Analysis | Method | Finding (example) |
|----------|--------|---------------------|
| Content mix | `value_counts()` on `type` | ~69% Movies, ~31% TV Shows |
| Genres | Split `listed_in`, explode, count | International Movies is top genre |
| Release years | Group by year + type | Growth in post-2015 content |
| Ratings | Group by rating + type | TV-MA most common |
| Countries | `primary_country` counts | US ~37% of titles |
| Catalog growth | Group by `year_added` | Peak: 2,136 titles in 2019 |
| Duration | Histogram / counts | Avg movie ~99 minutes |

**Insights** are generated automatically in `generate_insights()` — 8 bullet points you see on the Insights page.

---

## 9. Website Pages Explained

### Home (`/`)
- Hero + project description  
- 6 KPI stat cards (total titles, movie %, etc.)  
- Preview of static PNG charts  

### Dashboard (`/dashboard`)
- **Chart.js** charts loaded from `/api/charts` (JSON)  
- Static matplotlib images below  

### Insights (`/insights`)
- 8 data-driven insights + strategic takeaways  

### Explore (`/explore`)
- Search by title/director/cast  
- Filter by type, rating, country  
- Pagination via `/api/titles`  

---

## 10. API Endpoints (For Technical Interviews)

| Endpoint | Returns |
|----------|---------|
| `GET /api/stats` | KPI numbers (total titles, movie %, etc.) |
| `GET /api/charts` | JSON for all Chart.js graphs |
| `GET /api/insights` | List of insight strings |
| `GET /api/titles?q=&type=&rating=&country=&page=` | Filtered title list |
| `GET /api/filters` | Dropdown options for Explore page |

**Flow:** Browser `fetch()` → Flask route → `web_data.py` → Pandas → JSON → Chart.js renders.

---

## 11. How to Know If Data Has Changed

This is a common interview question. Here’s exactly how this project handles it:

### A. You replaced the raw CSV
1. Put new file in `data/netflix_titles.csv` (same column names).  
2. Run: `python src/netflix_analysis.py`  
3. This regenerates:
   - `outputs/netflix_cleaned.csv`
   - `outputs/*.png`
   - `outputs/insights_report.txt`
4. **Restart** the website: `python app.py`  
   - Flask caches dataframe on first load — **restart required** to see new data.

### B. Signs data changed on the website
| What to check | Before vs after |
|---------------|-----------------|
| Home page stats | Total titles, movie %, top rating |
| Insights page | Wording/numbers in 8 bullets |
| Dashboard charts | Different bar heights / line shapes |
| Explore search | New/removed titles |
| `outputs/netflix_cleaned.csv` | Row count, file modified date |

### C. Quick verification commands
```powershell
# Row count in raw vs cleaned
python -c "import pandas as pd; print(len(pd.read_csv('data/netflix_titles.csv'))); print(len(pd.read_csv('outputs/netflix_cleaned.csv')))"
```

### D. What does NOT auto-update
- The website does **not** watch the file system.  
- You must **re-run analysis** and **restart Flask** after data changes.  
- Chart.js uses live API; static PNGs need `netflix_analysis.py` re-run.

---

## 12. File Structure Reference

```
npro/
├── data/netflix_titles.csv       # Raw input — change this to update data
├── outputs/                      # Generated outputs (git-ignore optional)
│   ├── netflix_cleaned.csv
│   ├── insights_report.txt
│   └── 01_....png – 06_....png
├── src/
│   ├── netflix_analysis.py       # Core EDA & cleaning
│   └── web_data.py               # Data layer for website
├── app.py                        # Flask entry point
├── templates/                    # HTML (Jinja2)
├── static/css/, static/js/        # Frontend assets
├── netflix_analysis.ipynb        # Notebook version
├── requirements.txt
└── docs/PROJECT_REPORT.pdf       # This guide as PDF
```

---

## 13. How to Run (Quick Reference)

```powershell
cd "c:\Users\kadam\OneDrive\Desktop\npro"
pip install -r requirements.txt

# Step 1: Run analysis (generates outputs)
python src/netflix_analysis.py

# Step 2: Start website
python app.py

# Step 3: Open Chrome → http://127.0.0.1:5000
```

---

## 14. Interview Questions & Answers

### Q1: Tell me about your project in 30 seconds.
**A:** I analyzed Netflix’s catalog dataset using Python and Pandas, cleaned messy fields like duration and dates, found trends in genres and ratings, and built a Flask dashboard where users can view interactive charts, read insights, and search titles.

### Q2: What was the problem statement?
**A:** Raw catalog data was hard to explore and didn’t reveal trends. I solved it by cleaning the data, performing EDA, and building a web app to communicate insights to non-technical users.

### Q3: Why Flask and not Django?
**A:** Flask is lightweight and ideal for a small analytics dashboard. Django would be overkill for four pages and a few APIs.

### Q4: What is EDA?
**A:** Exploratory Data Analysis — understanding data through statistics and visualizations before modeling. Here we used counts, groupbys, and charts instead of ML.

### Q5: How did you handle missing values?
**A:** Filled categorical fields with `"Unknown"`, dropped invalid release years, and used `errors='coerce'` for date parsing so bad dates become NaT instead of crashing.

### Q6: How did you extract movie duration from text?
**A:** Used regex `(\d+)` on the duration column, then kept values only where string contains `"min"` or `"Season"`.

### Q7: Difference between notebook and website?
**A:** Notebook is for analysis workflow; website uses pre-cleaned CSV and APIs to serve the same logic to browsers.

### Q8: What is `/api/charts` doing?
**A:** Aggregates data with Pandas (groupby, value_counts), returns JSON, and Chart.js draws interactive graphs in the browser.

### Q9: How do you know data changed?
**A:** Re-run `netflix_analysis.py`, check row counts and modified dates on `netflix_cleaned.csv`, restart Flask, compare stats on the home page.

### Q10: What insights did you find?
**A:** ~69% movies; International Movies top genre; 70% titles from 2015+; TV-MA most common rating; US ~37%; peak additions in 2019; avg movie 99 min; 70% mature-rated.

### Q11: What would you improve next?
**A:** Database (PostgreSQL), auto-refresh on upload, user login, deploy to cloud (Render/AWS), add ML recommendation model.

### Q12: What is Pandas groupby?
**A:** Splits data into groups (e.g., by year and type), applies aggregation (count, mean), combines results — used for release year and rating charts.

### Q13: Static vs interactive charts?
**A:** Matplotlib PNGs are static exports for reports; Chart.js reads live JSON from Flask for interactive dashboard.

### Q14: What is `lru_cache` in web_data.py?
**A:** Caches the loaded dataframe in memory so every API call doesn’t re-read the CSV from disk — improves performance.

### Q15: Is this machine learning?
**A:** No, it’s descriptive analytics / BI. No training/prediction — only aggregation and visualization.

---

## 15. Key Metrics to Remember

| Metric | Value |
|--------|-------|
| Total titles | 7,787 |
| Movies | 5,377 (69.1%) |
| TV Shows | 2,410 (30.9%) |
| Top rating | TV-MA |
| Titles from 2015+ | 70% |
| Peak add year | 2019 (2,136 titles) |
| Avg movie length | 99 minutes |
| US content share | ~37% |

---

## 16. Conclusion

You built a **complete data project**: ingest → clean → analyze → visualize → deploy as a website. For interviews, emphasize **problem → approach → tools → results → what you’d improve**. Use this PDF as your study guide and open the live site in Chrome for demos.

---

*Generated for Netflix Data Analysis Project — Portfolio & Interview Preparation*
