const API_BASE = "/api/v1";

let revenueChartInstance = null;
let categoryChartInstance = null;
let regionalChartInstance = null;
let topProductsChartInstance = null;
let forecastChartInstance = null;

async function loadDashboard() {
    try {
        const [summary, trend, categories, topProducts, regional] = await Promise.all([
            fetchJSON(`${API_BASE}/sales/summary`),
            fetchJSON(`${API_BASE}/sales/revenue-trend?period=${getSelectedPeriod()}`),
            fetchJSON(`${API_BASE}/sales/categories`),
            fetchJSON(`${API_BASE}/sales/top-products?top_n=5`),
            fetchJSON(`${API_BASE}/sales/regional`),
        ]);

        updateKPI(summary);
        renderRevenueChart(trend);
        renderCategoryChart(categories);
        renderRegionalChart(regional);
        renderTopProductsChart(topProducts);
    } catch (err) {
        console.error("Dashboard load failed:", err);
    }
}

async function loadForecast() {
    const days = document.getElementById("forecastDays").value;
    try {
        const data = await fetchJSON(`${API_BASE}/predictions/forecast`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ days_ahead: parseInt(days) }),
        });
        renderForecastChart(data);
        document.getElementById("forecastMetrics").innerHTML = `
            <span>Model: <strong>${data.model_used}</strong></span>
            <span>MAE: <strong>$${data.mae}</strong></span>
            <span>R²: <strong>${data.r2_score}</strong></span>
        `;

        const recs = await fetchJSON(`${API_BASE}/predictions/recommendations?top_n=5`);
        renderRecommendations(recs);
    } catch (err) {
        console.error("Forecast load failed:", err);
    }
}

async function fetchJSON(url, options = {}) {
    const res = await fetch(url, options);
    if (!res.ok) {
        throw new Error(`HTTP ${res.status}: ${res.statusText}`);
    }
    return res.json();
}

function getSelectedPeriod() {
    return document.getElementById("periodSelect").value;
}

function updateKPI(summary) {
    document.getElementById("totalRevenue").textContent = formatCurrency(summary.total_revenue);
    document.getElementById("totalOrders").textContent = summary.total_orders.toLocaleString();
    document.getElementById("avgOrderValue").textContent = formatCurrency(summary.avg_order_value);
    document.getElementById("topProduct").textContent = summary.top_product || "N/A";
    document.getElementById("topCategory").textContent = summary.top_category || "N/A";
}

function renderRevenueChart(trend) {
    const ctx = document.getElementById("revenueChart").getContext("2d");
    if (revenueChartInstance) revenueChartInstance.destroy();

    revenueChartInstance = new Chart(ctx, {
        type: "line",
        data: {
            labels: trend.dates,
            datasets: [{
                label: "Revenue",
                data: trend.revenues,
                borderColor: "#3b82f6",
                backgroundColor: "rgba(59, 130, 246, 0.1)",
                fill: true,
                tension: 0.4,
                pointRadius: 3,
                pointHoverRadius: 6,
            }],
        },
        options: getChartOptions("Revenue ($)", (v) => formatCurrency(v)),
    });

    const growthEl = document.getElementById("growthRate");
    if (growthEl) {
        const g = trend.growth_rate;
        growthEl.textContent = (g >= 0 ? "+" : "") + g.toFixed(1) + "%";
        growthEl.style.color = g >= 0 ? "#22c55e" : "#ef4444";
    }
}

function renderCategoryChart(categories) {
    const ctx = document.getElementById("categoryChart").getContext("2d");
    if (categoryChartInstance) categoryChartInstance.destroy();

    const colors = ["#3b82f6", "#a78bfa", "#f59e0b", "#22c55e", "#ef4444", "#ec4899"];

    categoryChartInstance = new Chart(ctx, {
        type: "doughnut",
        data: {
            labels: categories.map((c) => c.category),
            datasets: [{
                data: categories.map((c) => c.revenue),
                backgroundColor: colors.slice(0, categories.length),
                borderWidth: 0,
            }],
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: "right",
                    labels: { color: "#94a3b8", padding: 12 },
                },
                tooltip: {
                    callbacks: {
                        label: (ctx) => {
                            const val = ctx.parsed;
                            const total = ctx.dataset.data.reduce((a, b) => a + b, 0);
                            const pct = ((val / total) * 100).toFixed(1);
                            return `${ctx.label}: $${val.toLocaleString()} (${pct}%)`;
                        },
                    },
                },
            },
        },
    });
}

function renderRegionalChart(regional) {
    const ctx = document.getElementById("regionalChart").getContext("2d");
    if (regionalChartInstance) regionalChartInstance.destroy();

    regionalChartInstance = new Chart(ctx, {
        type: "bar",
        data: {
            labels: regional.map((r) => r.region),
            datasets: [
                {
                    label: "Revenue",
                    data: regional.map((r) => r.total_revenue),
                    backgroundColor: "#3b82f6",
                    borderRadius: 4,
                },
                {
                    label: "Orders",
                    data: regional.map((r) => r.total_orders),
                    backgroundColor: "#a78bfa",
                    borderRadius: 4,
                },
            ],
        },
        options: getChartOptions("Amount ($)", (v) => formatCurrency(v)),
    });
}

function renderTopProductsChart(products) {
    const ctx = document.getElementById("topProductsChart").getContext("2d");
    if (topProductsChartInstance) topProductsChartInstance.destroy();

    const labels = products.map((p) => p.product);
    const data = products.map((p) => p.total_revenue);

    topProductsChartInstance = new Chart(ctx, {
        type: "bar",
        data: {
            labels,
            datasets: [{
                label: "Revenue",
                data,
                backgroundColor: [
                    "#3b82f6", "#a78bfa", "#f59e0b", "#22c55e", "#ef4444",
                ],
                borderRadius: 4,
            }],
        },
        options: {
            ...getChartOptions("Revenue ($)", (v) => formatCurrency(v)),
            indexAxis: "y",
        },
    });
}

function renderForecastChart(data) {
    const ctx = document.getElementById("forecastChart").getContext("2d");
    if (forecastChartInstance) forecastChartInstance.destroy();

    const labels = data.predictions.map((p) => p.date.slice(5));
    const values = data.predictions.map((p) => p.predicted_value);
    const upper = data.predictions.map((p) => p.upper_bound);
    const lower = data.predictions.map((p) => p.lower_bound);

    forecastChartInstance = new Chart(ctx, {
        type: "line",
        data: {
            labels,
            datasets: [
                {
                    label: "Upper Bound",
                    data: upper,
                    borderColor: "rgba(59, 130, 246, 0.2)",
                    backgroundColor: "rgba(59, 130, 246, 0.05)",
                    fill: "+1",
                    pointRadius: 0,
                    borderDash: [5, 5],
                },
                {
                    label: "Forecast",
                    data: values,
                    borderColor: "#3b82f6",
                    backgroundColor: "rgba(59, 130, 246, 0.1)",
                    fill: false,
                    tension: 0.3,
                    pointRadius: 2,
                },
                {
                    label: "Lower Bound",
                    data: lower,
                    borderColor: "rgba(59, 130, 246, 0.2)",
                    backgroundColor: "rgba(59, 130, 246, 0.05)",
                    fill: false,
                    pointRadius: 0,
                    borderDash: [5, 5],
                },
            ],
        },
        options: getChartOptions("Predicted Revenue ($)", (v) => formatCurrency(v)),
    });
}

function renderRecommendations(recs) {
    const tbody = document.getElementById("recommendationsBody");
    tbody.innerHTML = recs
        .map(
            (r) => `
            <tr>
                <td>${r.product}</td>
                <td>${r.category}</td>
                <td>${r.predicted_demand.toFixed(1)} units</td>
                <td>${r.recommended_stock}</td>
                <td>${(r.confidence * 100).toFixed(0)}%</td>
            </tr>
        `
        )
        .join("");
}

function formatCurrency(value) {
    return "$" + Number(value).toLocaleString(undefined, {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2,
    });
}

function getChartOptions(yLabel, tooltipFormat) {
    return {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                labels: { color: "#94a3b8", padding: 12 },
            },
            tooltip: {
                callbacks: {
                    label: (ctx) => {
                        const val = ctx.parsed.y;
                        return `${ctx.dataset.label}: ${tooltipFormat ? tooltipFormat(val) : val}`;
                    },
                },
            },
        },
        scales: {
            x: {
                ticks: { color: "#64748b", maxRotation: 45 },
                grid: { color: "rgba(51, 65, 85, 0.5)" },
            },
            y: {
                ticks: {
                    color: "#64748b",
                    callback: (v) => (tooltipFormat ? tooltipFormat(v) : v),
                },
                grid: { color: "rgba(51, 65, 85, 0.5)" },
            },
        },
    };
}

document.getElementById("periodSelect").addEventListener("change", loadDashboard);

loadDashboard();
loadForecast();
