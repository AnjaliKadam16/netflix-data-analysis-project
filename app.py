"""Flask web app for Netflix Data Analysis Project."""

import sys
from pathlib import Path

from flask import Flask, jsonify, render_template, request, send_from_directory

sys.path.insert(0, str(Path(__file__).parent / "src"))

from web_data import (  # noqa: E402
    get_chart_data,
    get_dataframe,
    get_filter_options,
    get_insights,
    get_summary_stats,
    search_titles,
)

app = Flask(__name__)
PROJECT_ROOT = Path(__file__).parent
OUTPUT_DIR = PROJECT_ROOT / "outputs"


@app.route("/")
def index():
    return render_template("index.html", stats=get_summary_stats())


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/insights")
def insights():
    return render_template("insights.html", insights=get_insights())


@app.route("/explore")
def explore():
    return render_template("explore.html", filters=get_filter_options())


@app.route("/outputs/<path:filename>")
def serve_outputs(filename):
    return send_from_directory(OUTPUT_DIR, filename)


@app.route("/api/stats")
def api_stats():
    return jsonify(get_summary_stats())


@app.route("/api/charts")
def api_charts():
    return jsonify(get_chart_data())


@app.route("/api/insights")
def api_insights():
    return jsonify({"insights": get_insights()})


@app.route("/api/titles")
def api_titles():
    return jsonify(
        search_titles(
            query=request.args.get("q", ""),
            content_type=request.args.get("type", ""),
            rating=request.args.get("rating", ""),
            country=request.args.get("country", ""),
            page=int(request.args.get("page", 1)),
            per_page=int(request.args.get("per_page", 20)),
        )
    )


@app.route("/api/filters")
def api_filters():
    return jsonify(get_filter_options())


@app.context_processor
def inject_globals():
    return {"stats": get_summary_stats()}


if __name__ == "__main__":
    get_dataframe()
    print("Netflix Analysis Web App — http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
