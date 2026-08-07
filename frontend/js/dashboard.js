const apiBase = "http://127.0.0.1:5000";
const metricsContainer = document.getElementById("metrics");

function createMetricCard(title, value, icon, subtitle, badgeClass = "bg-primary") {
  const card = document.createElement("div");
  card.className = "col-sm-6 col-xl-3";
  card.innerHTML = `
    <div class="card rounded-4 p-4 h-100">
      <div class="d-flex align-items-start justify-content-between mb-3">
        <div>
          <h6 class="text-uppercase text-muted mb-2">${title}</h6>
          <h3 class="fw-bold mb-1">${value}</h3>
          <p class="text-muted small mb-0">${subtitle}</p>
        </div>
        <div class="badge ${badgeClass} rounded-4 py-2 px-3"><i class="bi ${icon}"></i></div>
      </div>
    </div>
  `;
  return card;
}

function renderMetrics(summary) {
  metricsContainer.innerHTML = "";
  metricsContainer.appendChild(createMetricCard("Total Inventory", summary.total_inventory, "bi-stack", "Current stock units across network", "bg-primary text-white"));
  metricsContainer.appendChild(createMetricCard("Holding Cost", `₹${summary.holding_cost.toLocaleString()}`, "bi-currency-dollar", "Projected holding cost", "bg-info text-white"));
  metricsContainer.appendChild(createMetricCard("Transfer Cost", `₹${summary.transfer_cost.toLocaleString()}`, "bi-arrow-left-right", "Estimated transfer overhead", "bg-warning text-dark"));
  metricsContainer.appendChild(createMetricCard("Lost Sales", `₹${summary.lost_sales.toLocaleString()}`, "bi-graph-down-arrow", "Estimated lost revenue from stock-outs", "bg-danger text-white"));
}

function initializeChart(ctx, type, data, options = {}) {
  return new Chart(ctx, {
    type,
    data,
    options: {
      responsive: true,
      maintainAspectRatio: false,
      animation: { duration: 900, easing: "easeOutQuart" },
      plugins: {
        legend: { labels: { color: "#334155" } },
      },
      scales: {
        x: { ticks: { color: "#64748b" }, grid: { color: "rgba(148,163,184,0.15)" } },
        y: { ticks: { color: "#64748b" }, grid: { color: "rgba(148,163,184,0.15)" } },
      },
      ...options,
    },
  });
}

function renderCharts(charts) {
  const inventoryCtx = document.getElementById("inventoryDistributionChart").getContext("2d");
  const demandCtx = document.getElementById("demandChart").getContext("2d");
  const stockCtx = document.getElementById("stockStatusChart").getContext("2d");
  const salesCtx = document.getElementById("salesChart").getContext("2d");
  const holdingCtx = document.getElementById("holdingCostChart").getContext("2d");

  initializeChart(inventoryCtx, "bar", {
    labels: charts.inventory_distribution.map(item => item.label),
    datasets: [{
      label: "Units",
      data: charts.inventory_distribution.map(item => item.value),
      backgroundColor: ["#2563eb", "#0ea5e9", "#38bdf8", "#60a5fa"],
      borderRadius: 12,
      maxBarThickness: 36,
    }],
  });

  initializeChart(demandCtx, "line", {
    labels: charts.demand_vs_stock.map(item => item.label),
    datasets: [
      {
        label: "Demand",
        data: charts.demand_vs_stock.map(item => item.demand),
        borderColor: "#0ea5e9",
        backgroundColor: "rgba(14, 165, 233, 0.18)",
        fill: true,
        tension: 0.35,
        pointRadius: 4,
      },
      {
        label: "Stock",
        data: charts.demand_vs_stock.map(item => item.stock),
        borderColor: "#2563eb",
        backgroundColor: "rgba(37, 99, 235, 0.18)",
        fill: true,
        tension: 0.35,
        pointRadius: 4,
      },
    ],
  });

  initializeChart(stockCtx, "pie", {
    labels: charts.stock_status.map(item => item.label),
    datasets: [{
      data: charts.stock_status.map(item => item.value),
      backgroundColor: ["#10b981", "#f59e0b", "#ef4444"],
    }],
  }, {
    plugins: {
      legend: { position: "bottom" },
    },
  });

  initializeChart(salesCtx, "line", {
    labels: charts.monthly_sales.map(item => item.label),
    datasets: [{
      label: "Monthly Sales",
      data: charts.monthly_sales.map(item => item.sales),
      borderColor: "#2563eb",
      backgroundColor: "rgba(37, 99, 235, 0.18)",
      fill: true,
      tension: 0.35,
      pointRadius: 4,
    }],
  });

  initializeChart(holdingCtx, "bar", {
    labels: charts.holding_cost_by_location.map(item => item.label),
    datasets: [{
      label: "Holding Cost",
      data: charts.holding_cost_by_location.map(item => item.value),
      backgroundColor: "#38bdf8",
      borderRadius: 10,
      maxBarThickness: 36,
    }],
  });
}

async function fetchDashboard() {
  try {
    const response = await fetch(`${apiBase}/dashboard`);
    const data = await response.json();
    renderMetrics(data.summary);
    renderCharts(data.charts);
  } catch (error) {
    console.error("Dashboard fetch failed:", error);
    metricsContainer.innerHTML = `<div class="alert alert-danger">Unable to load dashboard data.</div>`;
  }
}

fetchDashboard();
