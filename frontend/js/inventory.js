const apiUrl = 'http://127.0.0.1:5000';
let inventoryData = [];
let currentPage = 1;
let pageSize = 10;
let sortKey = 'sku';
let sortAscending = true;

async function loadInventory() {
  try {
    const response = await fetch(`${apiUrl}/inventory`);
    const data = await response.json();
    inventoryData = data.items;
    renderInventory();
  } catch (error) {
    console.error('Failed to load inventory', error);
    document.getElementById('inventoryTableBody').innerHTML = '<tr><td colspan="11" class="text-center text-danger">Unable to load inventory data.</td></tr>';
  }
}

function compareItems(a, b) {
  const left = a[sortKey];
  const right = b[sortKey];

  if (typeof left === 'number' && typeof right === 'number') {
    return sortAscending ? left - right : right - left;
  }

  return sortAscending ? String(left).localeCompare(String(right)) : String(right).localeCompare(String(left));
}

function renderInventory() {
  const search = document.getElementById('searchInput').value.toLowerCase();
  const statusFilter = document.getElementById('statusFilter').value;

  let filtered = inventoryData.filter(item => {
    const matchesSearch = `${item.sku} ${item.name} ${item.category} ${item.warehouse} ${item.dark_store}`.toLowerCase().includes(search);
    const matchesStatus = !statusFilter || item.status === statusFilter;
    return matchesSearch && matchesStatus;
  });

  filtered.sort(compareItems);

  const totalPages = Math.max(1, Math.ceil(filtered.length / pageSize));
  currentPage = Math.min(currentPage, totalPages);
  const start = (currentPage - 1) * pageSize;
  const pageItems = filtered.slice(start, start + pageSize);

  const tbody = document.getElementById('inventoryTableBody');
  tbody.innerHTML = pageItems.map(item => `
    <tr>
      <td>${item.sku}</td>
      <td>${item.name}</td>
      <td>${item.category}</td>
      <td>${item.warehouse}</td>
      <td>${item.fulfilment_centre}</td>
      <td>${item.dark_store}</td>
      <td>${item.seller_inventory}</td>
      <td>${item.current_stock}</td>
      <td>${item.daily_demand}</td>
      <td>${item.safety_stock}</td>
      <td><span class="badge ${item.status === 'Low Stock' ? 'bg-warning text-dark' : item.status === 'Excess' ? 'bg-success' : 'bg-primary text-white'}">${item.status}</span></td>
    </tr>
  `).join('');

  renderPagination(totalPages);
}

function renderPagination(totalPages) {
  const pagination = document.getElementById('pagination');
  let markup = '';
  for (let i = 1; i <= totalPages; i++) {
    markup += `<li class="page-item ${i === currentPage ? 'active' : ''}"><a class="page-link" href="#" data-page="${i}">${i}</a></li>`;
  }
  pagination.innerHTML = markup;

  pagination.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', (e) => {
      e.preventDefault();
      currentPage = Number(link.getAttribute('data-page'));
      renderInventory();
    });
  });
}

document.getElementById('searchInput').addEventListener('input', () => {
  currentPage = 1;
  renderInventory();
});
document.getElementById('statusFilter').addEventListener('change', () => {
  currentPage = 1;
  renderInventory();
});
document.getElementById('pageSize').addEventListener('change', (e) => {
  pageSize = Number(e.target.value);
  currentPage = 1;
  renderInventory();
});
document.getElementById('refreshInventory').addEventListener('click', async () => {
  await loadInventory();
});

document.querySelectorAll('th.sortable').forEach(header => {
  header.addEventListener('click', () => {
    const key = header.getAttribute('data-key');
    if (sortKey === key) {
      sortAscending = !sortAscending;
    } else {
      sortKey = key;
      sortAscending = true;
    }
    renderInventory();
  });
});

loadInventory();
