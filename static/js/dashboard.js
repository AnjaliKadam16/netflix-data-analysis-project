const NETFLIX_RED = "#e50914";
const CHART_COLORS = [
  "#e50914",
  "#b81d24",
  "#564d4d",
  "#46d369",
  "#56b4e9",
  "#e69f00",
  "#cc79a7",
  "#999999",
];

Chart.defaults.color = "#a3a3a3";
Chart.defaults.borderColor = "#333";
Chart.defaults.font.family = "Inter, sans-serif";

async function loadCharts() {
  const res = await fetch("/api/charts");
  const data = await res.json();

  new Chart(document.getElementById("chartContentType"), {
    type: "doughnut",
    data: {
      labels: data.content_type.labels,
      datasets: [
        {
          data: data.content_type.values,
          backgroundColor: [NETFLIX_RED, "#564d4d"],
        },
      ],
    },
    options: { plugins: { legend: { position: "bottom" } } },
  });

  new Chart(document.getElementById("chartReleaseYears"), {
    type: "line",
    data: {
      labels: data.release_years.years,
      datasets: [
        {
          label: "Movies",
          data: data.release_years.movie,
          borderColor: NETFLIX_RED,
          backgroundColor: "rgba(229, 9, 20, 0.2)",
          fill: true,
          tension: 0.3,
        },
        {
          label: "TV Shows",
          data: data.release_years.tv,
          borderColor: "#56b4e9",
          backgroundColor: "rgba(86, 180, 233, 0.15)",
          fill: true,
          tension: 0.3,
        },
      ],
    },
    options: {
      scales: { y: { beginAtZero: true } },
      plugins: { legend: { position: "top" } },
    },
  });

  new Chart(document.getElementById("chartGenres"), {
    type: "bar",
    data: {
      labels: data.genres.labels,
      datasets: [
        {
          label: "Titles",
          data: data.genres.values,
          backgroundColor: CHART_COLORS,
        },
      ],
    },
    options: {
      indexAxis: "y",
      plugins: { legend: { display: false } },
    },
  });

  new Chart(document.getElementById("chartRatings"), {
    type: "bar",
    data: {
      labels: data.ratings.labels,
      datasets: [
        {
          label: "Movies",
          data: data.ratings.movie,
          backgroundColor: NETFLIX_RED,
        },
        {
          label: "TV Shows",
          data: data.ratings.tv,
          backgroundColor: "#564d4d",
        },
      ],
    },
    options: {
      scales: { x: { stacked: true }, y: { stacked: true, beginAtZero: true } },
    },
  });

  new Chart(document.getElementById("chartCountries"), {
    type: "bar",
    data: {
      labels: data.countries.labels,
      datasets: [
        {
          data: data.countries.values,
          backgroundColor: NETFLIX_RED,
        },
      ],
    },
    options: { plugins: { legend: { display: false } } },
  });

  new Chart(document.getElementById("chartGrowth"), {
    type: "line",
    data: {
      labels: data.catalog_growth.years,
      datasets: [
        {
          label: "Titles added",
          data: data.catalog_growth.values,
          borderColor: NETFLIX_RED,
          backgroundColor: "rgba(229, 9, 20, 0.15)",
          fill: true,
          tension: 0.3,
        },
      ],
    },
    options: { plugins: { legend: { display: false } } },
  });

  new Chart(document.getElementById("chartMovieDuration"), {
    type: "bar",
    data: {
      labels: data.movie_duration.labels,
      datasets: [
        {
          data: data.movie_duration.values,
          backgroundColor: "#46d369",
        },
      ],
    },
    options: { plugins: { legend: { display: false } } },
  });

  new Chart(document.getElementById("chartTvSeasons"), {
    type: "bar",
    data: {
      labels: data.tv_seasons.labels,
      datasets: [
        {
          data: data.tv_seasons.values,
          backgroundColor: "#56b4e9",
        },
      ],
    },
    options: {
      plugins: { legend: { display: false } },
      scales: { x: { title: { display: true, text: "Seasons" } } },
    },
  });
}

loadCharts().catch(console.error);
