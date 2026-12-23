const TITLES = {
  first_fit: 'First Fit',
  best_fit: 'Best Fit',
  worst_fit: 'Worst Fit'
};

function parseCsvNumbers(str) {
  return str
    .split(',')
    .map((s) => Number(s.trim()))
    .filter((n) => Number.isFinite(n) && n > 0);
}

function renderComparison(data) {
  document.getElementById('best-badge').textContent = `Best: ${TITLES[data.best_strategy]}`;
  const grid = document.getElementById('results-grid');
  grid.innerHTML = '';

  for (const key of ['first_fit', 'best_fit', 'worst_fit']) {
    const r = data.results[key];
    const card = document.createElement('section');
    card.className = 'card';

    const blocksHtml = r.blocks
      .map((b) => {
        const segs = b.processes
          .map((p) => {
            const pct = (p.size / b.original_size) * 100;
            return `<div class="seg-used" style="width:${pct}%">${p.process} (${p.size})</div>`;
          })
          .join('');
        return `
          <div>
            <div class="block-label">Block ${b.block_id} (${b.original_size} KB | Free: ${b.remaining_size} KB)</div>
            <div class="block-bar">${segs}</div>
          </div>
        `;
      })
      .join('');

    const rowsHtml = r.allocations
      .map(
        (a) => `
          <tr>
            <td>${a.process}</td>
            <td>${a.size} KB</td>
            <td class="${a.allocated ? 'status-ok' : 'status-fail'}">${a.allocated ? `Block ${a.block_id}` : 'Not Allocated'}</td>
          </tr>
        `
      )
      .join('');

    card.innerHTML = `
      <h2>${TITLES[key]}</h2>
      <div class="metrics">
        <div>Allocated: <strong>${r.allocated_count}/${r.allocations.length}</strong></div>
        <div>Utilization: <strong>${r.utilization_percent}%</strong></div>
        <div>Internal Frag: <strong>${r.internal_fragmentation_kb} KB</strong></div>
        <div>External Frag: <strong>${r.external_fragmentation_kb} KB</strong></div>
      </div>
      ${blocksHtml}
      <table>
        <thead><tr><th>Process</th><th>Size</th><th>Assignment</th></tr></thead>
        <tbody>${rowsHtml}</tbody>
      </table>
    `;
    grid.appendChild(card);
  }
}

async function runSimulation() {
  const errBox = document.getElementById('error-box');
  errBox.hidden = true;
  const blocks = parseCsvNumbers(document.getElementById('blocks-input').value);
  const processes = parseCsvNumbers(document.getElementById('processes-input').value);
  try {
    const res = await fetch('/api/compare', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ blocks, processes })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || 'Simulation failed');
    renderComparison(data);
  } catch (err) {
    errBox.textContent = err.message;
    errBox.hidden = false;
  }
}

document.getElementById('sim-form').addEventListener('submit', (e) => {
  e.preventDefault();
  runSimulation();
});

runSimulation();
