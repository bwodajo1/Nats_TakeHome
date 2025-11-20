document.addEventListener("DOMContentLoaded", () => {
    const select = document.getElementById("pitcherSelect");

    select.addEventListener("change", () => {
        const pitcher = select.value;
        if (pitcher) {
            fetchSummary(pitcher);
        } else {
            document.getElementById("summary").innerHTML = "";
        }
    });
});

async function fetchSummary(pitcherId) {
    try {
        const response = await fetch(`http://127.0.0.1:8000/summary/${pitcherId}`);
        const data = await response.json();
        renderSummaryTable(data);
    } catch (err) {
        console.error("Failed to fetch summary:", err);
    }
}

function renderSummaryTable(summary) {
    if (summary.error) {
        document.getElementById("summary").innerHTML = `<p style="color:red;">${summary.error}</p>`;
        return;
    }

    if (summary.length === 0) {
        document.getElementById("summary").innerHTML = `<p>No data available.</p>`;
        return;
    }

    let html = `
        <table class="fade-in" border="1" cellpadding="8" style="margin-top: 20px; border-collapse: collapse; width: 100%;">
            <thead>
                <tr>
                    <th>Pitch Type</th>
                    <th>Count</th>
                    <th>Usage %</th>
                    <th>Avg Speed</th>
                    <th>Avg HBreak</th>
                    <th>Avg IVB</th>
                    <th>Avg Spin</th>
                    <th>Avg Exit Speed</th>
                    <th>Avg Launch Angle</th>
                </tr>
            </thead>
            <tbody>
    `;

    for (const row of summary) {
        html += `
            <tr>
                <td>${row.pitch_type}</td>
                <td>${row.count}</td>
                <td>${row.usage_percentage}%</td>
                <td>${row.avg_speed}</td>
                <td>${row.avg_hbreak}</td>
                <td>${row.avg_ivb}</td>
                <td>${row.avg_spin}</td>
                <td>${row.avg_exit_speed}</td>
                <td>${row.avg_launch_angle}</td>
            </tr>
        `;
    }

    html += "</tbody></table>";

    document.getElementById("summary").innerHTML = html;
}
