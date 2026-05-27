# Netflix Data Analysis Project

Performed data cleaning and exploratory data analysis on Netflix's catalog using **Python**, **Pandas**, **NumPy**, and **Matplotlib**. Analyzed trends in genres, ratings, release years, and content distribution. Created visual dashboards and generated actionable insights from a large dataset (~8,800 titles).

## Features

- **Data cleaning**: Missing values, date parsing, duration extraction, genre normalization
- **EDA**: Content type split, release year trends, rating distribution, genre popularity, country analysis, catalog growth
- **Visual dashboards**: 6 publication-ready charts saved to `outputs/`
- **Actionable insights**: Automated insight report (`outputs/insights_report.txt`)

## Project Structure

```
npro/
├── data/
│   └── netflix_titles.csv      # Source dataset
├── outputs/                    # Generated charts & reports
├── src/
│   └── netflix_analysis.py     # Main analysis script
├── netflix_analysis.ipynb      # Interactive notebook
├── requirements.txt
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
```

## Run Analysis

```bash
python src/netflix_analysis.py
```

Or open `netflix_analysis.ipynb` in Jupyter for an interactive walkthrough.

## Run the Website

```bash
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

### Web App Features

| Page | Description |
|------|-------------|
| **Home** | Project overview, KPI stats, sample charts |
| **Dashboard** | Interactive Chart.js visualizations + static exports |
| **Insights** | Actionable findings from the analysis |
| **Explore** | Search & filter the full Netflix catalog |

## Dataset

Uses the public [Netflix Titles](https://www.kaggle.com/datasets/shailajakodag1/netflix-titlescsv) dataset (TidyTuesday / Kaggle). Columns include: `type`, `title`, `director`, `cast`, `country`, `date_added`, `release_year`, `rating`, `duration`, `listed_in`, `description`.

## Output Charts

| Chart | Description |
|-------|-------------|
| `01_content_type_distribution.png` | Movies vs TV Shows |
| `02_release_year_trends.png` | Release year trends by type |
| `03_rating_analysis.png` | Rating distribution |
| `04_genre_analysis.png` | Top genres & movie/TV comparison |
| `05_country_and_catalog_growth.png` | Countries & titles added per year |
| `06_duration_analysis.png` | Movie length & TV season counts |

## Project Report (PDF)

Full study guide for interviews — problem statement, architecture, tech stack, data-change detection, Q&A:

- **PDF:** `docs/PROJECT_REPORT.pdf`
- **Markdown:** `docs/PROJECT_REPORT.md`

Regenerate PDF: `python docs/generate_pdf.py`

## Tech Stack

- Python 3.10+
- Pandas, NumPy, Matplotlib, Seaborn
- Flask, Chart.js, HTML/CSS/JavaScript
- Jupyter (optional)
