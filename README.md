# Smart Inventory Placement & Fulfillment Optimization Dashboard

## Overview
This hackathon-ready web application helps modern Indian retailers optimize inventory placement across warehouses, fulfilment centres, dark stores, and seller-owned inventory. It surfaces inventory health, demand insights, cost drivers, and actionable transfer recommendations.

## Features
- Responsive Bootstrap 5 admin dashboard
- Inventory distribution, demand vs stock, stock status, monthly sales, and holding cost charts with Chart.js
- Inventory page with search, filter, sort, and pagination
- Recommendation engine for stock transfers between locations
- Operational reports for inventory, transfer, holding cost, stock-out, and lost sales
- Modular Flask backend with REST APIs
- MySQL-compatible schema and sample data

## Project Structure
```
InventoryHackathon/
  backend/
    app.py
    routes.py
    database.py
    recommendation.py
    requirements.txt
  database/
    schema.sql
    sample_data.sql
  frontend/
    css/
      style.css
    js/
      dashboard.js
      inventory.js
      recommendation.js
      reports.js
    dashboard.html
    inventory.html
    index.html
    recommendation.html
    reports.html
  README.md
```

## Installation
1. Create a Python virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
2. Install backend dependencies
   ```bash
   pip install -r backend/requirements.txt
   ```
3. Create the MySQL database and import SQL files
   ```bash
   mysql -u root -p < database/schema.sql
   mysql -u root -p < database/sample_data.sql
   ```

## Database Setup
- Ensure MySQL is installed and running.
- The SQL files create `inventory_hackathon` and populate products, locations, inventory, sales, recommendations, and transfers.
- For a local demo without MySQL, the backend uses in-memory sample data.
- To enable MySQL-backed mode, set database connection environment variables before running the backend.

Example Windows command prompt:
```bash
set DB_USER=root
set DB_PASSWORD=your_password
set DB_HOST=127.0.0.1
set DB_PORT=3306
set DB_NAME=inventory_hackathon
python backend\app.py
```

Example PowerShell:
```powershell
$env:DB_USER = 'root'
$env:DB_PASSWORD = 'your_password'
$env:DB_HOST = '127.0.0.1'
$env:DB_PORT = '3306'
$env:DB_NAME = 'inventory_hackathon'
python backend\app.py
```

## Run Flask Backend
```bash
cd backend
python app.py
```

## Open Frontend
Open the frontend HTML files directly in your browser, or serve them with a static web server such as:
```bash
cd frontend
python -m http.server 8000
```
Then open `http://localhost:8000/index.html`.

## API Endpoints
- `GET /dashboard`
- `GET /inventory`
- `GET /recommendations`
- `GET /reports`
- `POST /transfer`
- `POST /updateInventory`

## Screenshots
- Dashboard with KPI cards and interactive charts
- Inventory table with search, filter, and pagination
- Recommendations page with transfer actions
- Reports page with operational summaries

## Notes
- The frontend uses modern Bootstrap and Chart.js for a professional admin UI.
- The backend is structured for modular expansion and easy integration with MySQL.
