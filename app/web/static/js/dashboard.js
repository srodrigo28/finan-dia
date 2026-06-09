const periodDropdown = document.querySelector("[data-period-dropdown]");
const periodTrigger = document.querySelector("[data-period-trigger]");
const periodMenu = document.querySelector("[data-period-menu]");
const periodLabel = document.querySelector("[data-period-label]");
const periodOptions = document.querySelectorAll("[data-period-option]");
const summaryCardsContainer = document.querySelector("#summary-cards");
const distributionList = document.querySelector("#distribution-list");
const headerPeriodText = document.querySelector("#header-period-text");
const lineLegend = document.querySelector("#line-legend");
const totalMovedValue = document.querySelector("#total-moved-value");
const totalMovedChange = document.querySelector("#total-moved-change");
const chartToggleButtons = document.querySelectorAll("[data-chart-view]");
const lineChartPanel = document.querySelector("#line-chart-panel");
const pieChartPanel = document.querySelector("#pie-chart-panel");

let comparisonChart;
let distributionChart;
let currentPeriod = "day";
let currentChartView = "line";

const periodLabels = {
  day: "Dia",
  week: "Semana",
  month: "Mês",
};

const seriesLabels = {
  orcamentos: "Orçamentos",
  aguardando: "Aguardando",
  aprovados: "Aprovados",
  clientes: "Clientes",
};

function showToast(text, background) {
  Toastify({
    text,
    duration: 3500,
    gravity: "top",
    position: "right",
    stopOnFocus: true,
    style: {
      background,
      borderRadius: "16px",
      boxShadow: "0 18px 42px rgba(0,0,0,.35)",
      fontFamily: "Outfit, sans-serif",
    },
  }).showToast();
}

function setPeriodControls(period) {
  if (periodLabel) {
    periodLabel.textContent = periodLabels[period] || periodLabels.day;
  }

  periodOptions.forEach((option) => {
    option.classList.toggle("is-active", option.dataset.value === period);
  });
}

function renderLegend(colors) {
  lineLegend.innerHTML = Object.entries(seriesLabels)
    .map(
      ([key, label]) => `
        <div class="flex items-center gap-2">
          <span class="h-3 w-3 rounded-full" style="background:${colors[key]}"></span>
          <span>${label}</span>
        </div>
      `,
    )
    .join("");
}

function renderSummaryCards(summary, colors) {
  summaryCardsContainer.innerHTML = summary
    .map(
      (item) => `
        <article class="rounded-[1.25rem] border border-white/10 bg-[#0a1224]/85 p-4 transition hover:-translate-y-0.5 hover:border-white/20 sm:p-5">
          <div class="mb-3 flex items-center gap-3">
            <div class="flex h-11 w-11 items-center justify-center rounded-xl sm:h-12 sm:w-12" style="background:${colors[item.key]}1f;color:${colors[item.key]}">
              <i data-lucide="${item.icon}" class="h-5 w-5 sm:h-6 sm:w-6"></i>
            </div>
            <div class="flex min-w-0 items-center gap-2 sm:gap-3">
              <span class="shrink-0 text-3xl font-bold text-white sm:text-4xl">${item.value}</span>
              <p class="truncate text-base text-slate-300 sm:text-lg">${item.label}</p>
            </div>
          </div>
          <p class="mt-3 text-center whitespace-nowrap text-[13px] font-medium leading-none text-emerald-400 sm:text-[16px]">${item.change} <span class="inline-block align-middle">↗</span></p>
        </article>
      `,
    )
    .join("");
}

function renderDistributionList(distribution, colors) {
  distributionList.innerHTML = distribution
    .map(
      (item) => `
        <div class="flex items-center justify-between gap-4 rounded-2xl border border-white/8 bg-white/[0.03] px-4 py-3">
          <div class="flex items-center gap-3">
            <span class="h-3.5 w-3.5 rounded-full" style="background:${colors[item.key]}"></span>
            <span class="text-2xl text-slate-200">${item.label}</span>
          </div>
          <div class="text-right text-2xl text-slate-300">
            <span>${item.value}</span>
            <span class="ml-2 text-slate-500">(${item.percentage}%)</span>
          </div>
        </div>
      `,
    )
    .join("");
}

function ensureCharts(colors) {
  if (!comparisonChart) {
    comparisonChart = new Chart(document.querySelector("#comparison-chart"), {
      type: "line",
      data: { labels: [], datasets: [] },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        animation: { duration: 550, easing: "easeOutQuart" },
        plugins: { legend: { display: false } },
        scales: {
          x: {
            ticks: { color: "#94a3b8" },
            grid: { color: "rgba(148,163,184,0.08)" },
          },
          y: {
            beginAtZero: true,
            ticks: { color: "#94a3b8", stepSize: 1 },
            grid: { color: "rgba(148,163,184,0.08)" },
          },
        },
      },
    });
  }

  if (!distributionChart) {
    distributionChart = new Chart(document.querySelector("#distribution-chart"), {
      type: "doughnut",
      data: {
        labels: [],
        datasets: [{ data: [], backgroundColor: [], borderWidth: 0 }],
      },
      options: {
        responsive: true,
        cutout: "62%",
        plugins: { legend: { display: false } },
        animation: { duration: 500, easing: "easeOutQuart" },
      },
    });
  }
}

function updateCharts(data) {
  const datasetConfig = Object.entries(seriesLabels).map(([key, label]) => ({
    label,
    data: data.datasets[key],
    borderColor: data.colors[key],
    backgroundColor: data.colors[key],
    borderWidth: 3,
    tension: 0.38,
    pointRadius: 0,
    pointHoverRadius: 4,
  }));

  comparisonChart.data.labels = data.line_labels;
  comparisonChart.data.datasets = datasetConfig;
  comparisonChart.update();

  distributionChart.data.labels = data.distribution.map((item) => item.label);
  distributionChart.data.datasets[0].data = data.distribution.map((item) => item.value);
  distributionChart.data.datasets[0].backgroundColor = data.distribution.map((item) => data.colors[item.key]);
  distributionChart.update();
}

function updateDashboard(data) {
  headerPeriodText.textContent = "Aqui está o resumo.";
  totalMovedValue.textContent = data.total_moved.value;
  totalMovedChange.textContent = data.total_moved.change;

  renderLegend(data.colors);
  renderSummaryCards(data.summary, data.colors);
  renderDistributionList(data.distribution, data.colors);
  ensureCharts(data.colors);
  updateCharts(data);
  lucide.createIcons();
}

function setChartView(view) {
  currentChartView = view;
  chartToggleButtons.forEach((button) => {
    button.classList.toggle("is-active", button.dataset.chartView === view);
  });
  lineChartPanel.classList.toggle("hidden", view !== "line");
  pieChartPanel.classList.toggle("hidden", view !== "pie");
}

function closePeriodMenu() {
  if (!periodMenu || !periodTrigger) {
    return;
  }
  periodMenu.classList.add("hidden");
  periodTrigger.setAttribute("aria-expanded", "false");
}

function togglePeriodMenu() {
  if (!periodMenu || !periodTrigger) {
    return;
  }
  const isOpen = !periodMenu.classList.contains("hidden");
  periodMenu.classList.toggle("hidden", isOpen);
  periodTrigger.setAttribute("aria-expanded", String(!isOpen));
}

async function loadDashboard(period) {
  currentPeriod = period;
  setPeriodControls(period);

  try {
    const response = await fetch(`/api/dashboard/overview?period=${period}`);
    const result = await response.json();

    if (!response.ok) {
      if (response.status === 401 && result.message) {
        window.location.href = "/login";
        return;
      }
      showToast(result.message || "Nao foi possivel carregar a dashboard.", "linear-gradient(135deg, #ef4444, #b91c1c)");
      return;
    }

    updateDashboard(result.data);
  } catch (error) {
    showToast("Falha ao carregar dados da dashboard.", "linear-gradient(135deg, #ef4444, #b91c1c)");
  }
}

if (periodTrigger) {
  periodTrigger.addEventListener("click", togglePeriodMenu);
}

periodOptions.forEach((option) => {
  option.addEventListener("click", () => {
    closePeriodMenu();
    loadDashboard(option.dataset.value);
  });
});

chartToggleButtons.forEach((button) => {
  button.addEventListener("click", () => setChartView(button.dataset.chartView));
});

document.addEventListener("click", (event) => {
  if (!periodDropdown || periodDropdown.contains(event.target)) {
    return;
  }
  closePeriodMenu();
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    closePeriodMenu();
  }
});

setPeriodControls(currentPeriod);
setChartView(currentChartView);
loadDashboard(currentPeriod);
lucide.createIcons();
