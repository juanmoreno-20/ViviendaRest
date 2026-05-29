// SIDEBAR GLOBAL
function toggleSidebar() {
    const sidebar = document.getElementById("sidebar");
    const content = document.getElementById("content");

    if (!sidebar || !content) return;

    sidebar.classList.toggle("active");
    content.classList.toggle("shift");
}


// DASHBOARD
document.addEventListener("DOMContentLoaded", () => {

    if (typeof Chart === "undefined") return;

    const chartEstados = document.getElementById('chartEstados');
    const chartTotal = document.getElementById('chartTotal');
    const chartFechas = document.getElementById('chartFechas');

    // 🎯 DONUT (Estados)
    if (chartEstados && typeof estadosData !== "undefined") {
        new Chart(chartEstados, {
            type: 'doughnut',
            data: {
                labels: ['Pendiente', 'Revisión', 'En reparación', 'Finalizado'],
                datasets: [{
                    data: [
                        estadosData.pendiente,
                        estadosData.revision,
                        estadosData.en_reparacion,
                        estadosData.finalizado
                    ],
                    backgroundColor: ['#6b7280', '#f59e0b', '#8b5cf6', '#22c55e']
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: {
                            color: "white"
                        }
                    }
                }
            }
        });
    }

    // TOTAL
    if (chartTotal && typeof estadosData !== "undefined") {
        new Chart(chartTotal, {
            type: 'bar',
            data: {
                labels: ['Solicitudes'],
                datasets: [{
                    label: 'Total',
                    data: [
                        estadosData.pendiente +
                        estadosData.revision +
                        estadosData.en_reparacion +
                        estadosData.finalizado
                    ],
                    backgroundColor: '#3b82f6'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: {
                            color: "white"
                        }
                    }
                },
                scales: {
                    y: {
                        ticks: { color: "white" }
                    },
                    x: {
                        ticks: { color: "white" }
                    }
                }
            }
        });
    }

    // HISTÓRICO (NUEVO NIVEL PRO)
    if (chartFechas && typeof fechasLabels !== "undefined") {
        new Chart(chartFechas, {
            type: 'line',
            data: {
                labels: fechasLabels,
                datasets: [{
                    label: 'Solicitudes por fecha',
                    data: fechasValores,
                    borderColor: '#3b82f6',
                    backgroundColor: 'rgba(59,130,246,0.2)',
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: {
                            color: "white"
                        }
                    }
                },
                scales: {
                    y: {
                        ticks: { color: "white" }
                    },
                    x: {
                        ticks: { color: "white" }
                    }
                }
            }
        });
    }

});