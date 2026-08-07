"""API route module for the inventory optimization dashboard.

This module exposes REST endpoints for dashboard metrics, inventory, recommendations,
reports, and inventory transfer actions.
"""

from flask import jsonify, request
from database import get_inventory_data, update_inventory_item, record_transfer
from recommendation import build_recommendations, calculate_metrics


def register_routes(app):
    @app.get("/dashboard")
    def dashboard():
        products = get_inventory_data()
        metrics = calculate_metrics(products)

        chart_payload = {
            "inventory_distribution": [
                {"label": "Warehouse", "value": 24},
                {"label": "Fulfilment Centre", "value": 13},
                {"label": "Dark Store", "value": 9},
                {"label": "Seller Inventory", "value": 4},
            ],
            "demand_vs_stock": [
                {"label": "Week 1", "demand": 160, "stock": 180},
                {"label": "Week 2", "demand": 175, "stock": 170},
                {"label": "Week 3", "demand": 190, "stock": 165},
                {"label": "Week 4", "demand": 200, "stock": 172},
            ],
            "stock_status": [
                {"label": "Healthy", "value": sum(1 for item in products if item["status"] == "Healthy")},
                {"label": "Low Stock", "value": sum(1 for item in products if item["status"] == "Low Stock")},
                {"label": "Excess", "value": sum(1 for item in products if item["status"] == "Excess")},
            ],
            "monthly_sales": [
                {"label": "Jan", "sales": 3200},
                {"label": "Feb", "sales": 3800},
                {"label": "Mar", "sales": 4100},
                {"label": "Apr", "sales": 4600},
                {"label": "May", "sales": 5120},
            ],
            "holding_cost_by_location": [
                {"label": "WH-01", "value": 1040},
                {"label": "WH-02", "value": 860},
                {"label": "FC-01", "value": 520},
                {"label": "DS-01", "value": 410},
            ],
        }

        return jsonify({"summary": metrics, "charts": chart_payload})

    @app.get("/inventory")
    def inventory():
        return jsonify({"items": get_inventory_data()})

    @app.get("/recommendations")
    def recommendations():
        return jsonify({"recommendations": build_recommendations(get_inventory_data())})

    @app.get("/reports")
    def reports():
        products = get_inventory_data()
        metrics = calculate_metrics(products)

        return jsonify({
            "inventory_summary": {
                "total_skus": len(products),
                "healthy_items": sum(1 for item in products if item["status"] == "Healthy"),
                "low_stock_items": sum(1 for item in products if item["status"] == "Low Stock"),
            },
            "transfer_report": {
                "transfers": 12,
                "avg_transfer_cost": round(metrics["transfer_cost"] / 12, 2) if metrics["transfer_cost"] else 0.0,
            },
            "holding_cost_report": {
                "total_holding_cost": metrics["holding_cost"],
                "highest_location": "WH-01",
            },
            "stock_out_report": {
                "stock_out_events": sum(1 for item in products if item["current_stock"] < item["daily_demand"]),
                "risk_items": sum(1 for item in products if item["current_stock"] < item["daily_demand"] + item["safety_stock"]),
            },
            "lost_sales_report": {
                "lost_sales_units": sum(max(0, item["daily_demand"] - item["current_stock"]) for item in products),
                "estimated_revenue_loss": metrics["lost_sales"],
            },
        })

    @app.post("/transfer")
    def transfer():
        payload = request.get_json(silent=True) or {}
        saved = record_transfer(payload)

        return jsonify({
            "success": True,
            "message": "Transfer request logged successfully",
            "saved_to_db": saved,
            "payload": payload,
        })

    @app.post("/updateInventory")
    def update_inventory():
        payload = request.get_json(silent=True) or {}
        sku = payload.get("sku")
        current_stock = payload.get("current_stock")

        if not sku or current_stock is None:
            return jsonify({"success": False, "message": "SKU and current_stock are required"}), 400

        updated = update_inventory_item(sku, current_stock)
        if updated:
            return jsonify({"success": True, "message": "Inventory updated", "item": updated})

        return jsonify({"success": False, "message": "SKU not found"}), 404
