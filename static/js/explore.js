let currentPage = 1;

async function fetchTitles(page = 1) {
  const q = document.getElementById("searchInput").value.trim();
  const type = document.getElementById("filterType").value;
  const rating = document.getElementById("filterRating").value;
  const country = document.getElementById("filterCountry").value;

  const params = new URLSearchParams({ page, per_page: 20 });
  if (q) params.set("q", q);
  if (type) params.set("type", type);
  if (rating) params.set("rating", rating);
  if (country) params.set("country", country);

  const res = await fetch(`/api/titles?${params}`);
  return res.json();
}

function renderTitles(data) {
  const grid = document.getElementById("titlesGrid");
  const meta = document.getElementById("resultsMeta");

  meta.textContent = `Showing ${data.items.length} of ${data.total.toLocaleString()} titles (page ${data.page} of ${data.pages})`;

  if (data.items.length === 0) {
    grid.innerHTML = '<p class="results-meta">No titles match your filters.</p>';
    return;
  }

  grid.innerHTML = data.items
    .map(
      (item) => `
    <article class="title-card">
      <h3>${escapeHtml(item.title)}</h3>
      <div class="title-meta">
        <span class="badge ${item.type === "Movie" ? "movie" : "tv"}">${item.type}</span>
        <span class="badge">${item.release_year}</span>
        <span class="badge rating">${item.rating}</span>
        <span class="badge">${escapeHtml(item.country)}</span>
      </div>
      <p><strong>${item.duration}</strong> · ${escapeHtml(item.genres)}</p>
      <p>${escapeHtml(item.description)}</p>
    </article>
  `
    )
    .join("");
}

function renderPagination(data) {
  const nav = document.getElementById("pagination");
  if (data.pages <= 1) {
    nav.innerHTML = "";
    return;
  }

  let html = `<button ${data.page <= 1 ? "disabled" : ""} data-page="${data.page - 1}">← Prev</button>`;

  const start = Math.max(1, data.page - 2);
  const end = Math.min(data.pages, data.page + 2);
  for (let i = start; i <= end; i++) {
    html += `<button class="${i === data.page ? "active" : ""}" data-page="${i}">${i}</button>`;
  }

  html += `<button ${data.page >= data.pages ? "disabled" : ""} data-page="${data.page + 1}">Next →</button>`;
  nav.innerHTML = html;

  nav.querySelectorAll("button[data-page]").forEach((btn) => {
    btn.addEventListener("click", () => {
      currentPage = parseInt(btn.dataset.page, 10);
      loadPage(currentPage);
    });
  });
}

function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text ?? "";
  return div.innerHTML;
}

async function loadPage(page) {
  const data = await fetchTitles(page);
  currentPage = data.page;
  renderTitles(data);
  renderPagination(data);
  window.scrollTo({ top: 0, behavior: "smooth" });
}

document.getElementById("searchBtn").addEventListener("click", () => {
  currentPage = 1;
  loadPage(1);
});

document.getElementById("searchInput").addEventListener("keydown", (e) => {
  if (e.key === "Enter") {
    currentPage = 1;
    loadPage(1);
  }
});

loadPage(1);
