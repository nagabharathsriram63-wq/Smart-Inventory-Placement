const apiUrl = 'http://127.0.0.1:5000';

async function loadRecommendations() {
  try {
    const response = await fetch(`${apiUrl}/recommendations`);
    const data = await response.json();
    const container = document.getElementById('recommendationsContainer');

    if (!data.recommendations.length) {
      container.innerHTML = '<div class="col-12"><div class="alert alert-success">No immediate actions required. Inventory network is balanced.</div></div>';
      return;
    }

    container.innerHTML = data.recommendations.map(item => `
      <div class="col-md-6">
        <div class="card border-0 shadow-sm rounded-4 p-4 h-100">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <div>
              <h5 class="fw-bold mb-1">SKU ${item.id}</h5>
              <small class="text-muted">Recommendation for transfer optimization</small>
            </div>
            <span class="badge bg-primary">Action</span>
          </div>
          <ul class="list-unstyled mb-0 text-muted">
            <li class="mb-2"><strong>Current Location:</strong> ${item.current_location}</li>
            <li class="mb-2"><strong>Recommended Location:</strong> ${item.recommended_location}</li>
            <li class="mb-2"><strong>Quantity to Move:</strong> ${item.quantity_to_move}</li>
            <li class="mb-2"><strong>Estimated Cost Saving:</strong> ₹${item.estimated_cost_saving}</li>
            <li><strong>Expected Delivery Improvement:</strong> ${item.expected_delivery_improvement}</li>
          </ul>
        </div>
      </div>
    `).join('');
  } catch (error) {
    console.error('Failed to load recommendations', error);
    document.getElementById('recommendationsContainer').innerHTML = '<div class="col-12"><div class="alert alert-danger">Unable to load recommendations.</div></div>';
  }
}

loadRecommendations();
