let chartDonut = null;
let chartBar = null;
let chartLine = null;

document.addEventListener("DOMContentLoaded", () => {

    if (!window.Chart || !estadosData) return;

    const dataEstados = {
        pendiente: estadosData.pendiente || 0,
        revision: estadosData.revision || 0,
        en_reparacion: estadosData.en_reparacion || 0,
        finalizado: estadosData.finalizado || 0
    };

    const valores = Object.values(dataEstados);

    // DONUT
    const donutCanvas = document.getElementById('chartEstados');
    if (donutCanvas) {

        if (chartDonut) chartDonut.destroy();

        chartDonut = new Chart(donutCanvas, {
            type: 'doughnut',
            data: {
                labels: ['Pendiente', 'Revisión', 'Reparación', 'Finalizado'],
                datasets: [{
                    data: valores,
                    backgroundColor: ['#64748b','#f59e0b','#8b5cf6','#22c55e'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                cutout: '65%',
                plugins: {
                    legend: {
                        labels: { color: '#cbd5f5' }
                    }
                }
            }
        });
    }

    // BARRAS
    const barCanvas = document.getElementById('chartBar');
    if (barCanvas) {

        if (chartBar) chartBar.destroy();

        chartBar = new Chart(barCanvas, {
            type: 'bar',
            data: {
                labels: ['Pendiente', 'Revisión', 'Reparación', 'Finalizado'],
                datasets: [{
                    data: valores,
                    backgroundColor: ['#64748b','#f59e0b','#8b5cf6','#22c55e'],
                    borderRadius: 8
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    x: { ticks: { color: '#cbd5f5' }, grid: { display: false }},
                    y: { ticks: { color: '#cbd5f5' }, grid: { color: '#1e293b' }}
                }
            }
        });
    }

    // LÍNEA
    const lineCanvas = document.getElementById('chartLine');
    if (lineCanvas && fechasLabels && fechasLabels.length > 0) {

        if (chartLine) chartLine.destroy();

        chartLine = new Chart(lineCanvas, {
            type: 'line',
            data: {
                labels: fechasLabels,
                datasets: [{
                    data: fechasValores || [],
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
                    legend: { labels: { color: '#cbd5f5' } }
                },
                scales: {
                    x: { ticks: { color: '#cbd5f5' }},
                    y: { ticks: { color: '#cbd5f5' }}
                }
            }
        });
    }

});