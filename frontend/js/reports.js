const apiUrl = 'http://127.0.0.1:5000';

async function loadReports() {
  try {
    const response = await fetch(`${apiUrl}/reports`);
    const data = await response.json();
    const container = document.getElementById('reportsContainer');

    container.innerHTML = `
      <div class="col-md-6">
        <div class="card shadow-sm rounded-4 p-4 h-100">
          <h5 class="fw-bold mb-3">Inventory Summary</h5>
          <p><strong>Total SKUs:</strong> ${data.inventory_summary.total_skus}</p>
          <p><strong>Healthy Items:</strong> ${data.inventory_summary.healthy_items}</p>
          <p><strong>Low Stock Items:</strong> ${data.inventory_summary.low_stock_items}</p>
        </div>
      </div>
      <div class="col-md-6">
        <div class="card shadow-sm rounded-4 p-4 h-100">
          <h5 class="fw-bold mb-3">Transfer Report</h5>
          <p><strong>Transfers:</strong> ${data.transfer_report.transfers}</p>
          <p><strong>Average Transfer Cost:</strong> ₹${data.transfer_report.avg_transfer_cost}</p>
        </div>
      </div>
      <div class="col-md-6">
        <div class="card shadow-sm rounded-4 p-4 h-100">
          <h5 class="fw-bold mb-3">Holding Cost Report</h5>
          <p><strong>Total Holding Cost:</strong> ₹${data.holding_cost_report.total_holding_cost}</p>
          <p><strong>Highest Location:</strong> ${data.holding_cost_report.highest_location}</p>
        </div>
      </div>
      <div class="col-md-6">
        <div class="card shadow-sm rounded-4 p-4 h-100">
          <h5 class="fw-bold mb-3">Stock-out Report</h5>
          <p><strong>Stock-out Events:</strong> ${data.stock_out_report.stock_out_events}</p>
          <p><strong>Risk Items:</strong> ${data.stock_out_report.risk_items}</p>
        </div>
      </div>
      <div class="col-md-12">
        <div class="card shadow-sm rounded-4 p-4 h-100">
          <h5 class="fw-bold mb-3">Lost Sales Report</h5>
          <p><strong>Lost Sales Units:</strong> ${data.lost_sales_report.lost_sales_units}</p>
          <p><strong>Estimated Revenue Loss:</strong> ₹${data.lost_sales_report.estimated_revenue_loss}</p>
        </div>
      </div>
    `;
  } catch (error) {
    console.error('Failed to load reports', error);
    document.getElementById('reportsContainer').innerHTML = '<div class="col-12"><div class="alert alert-danger">Unable to load reports.</div></div>';
  }
}

loadReports();
