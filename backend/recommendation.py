"""Business logic for inventory placement recommendations."""

from typing import Dict, List, Any


def build_recommendations(products: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    recommendations: List[Dict[str, Any]] = []

    for item in products:
        current_stock = item["current_stock"]
        demand = item["daily_demand"]
        safety_stock = item["safety_stock"]

        if current_stock < demand:
            recommendations.append(
                {
                    "id": item["id"],
                    "sku": item["sku"],
                    "product_name": item["name"],
                    "current_location": item["warehouse"],
                    "recommended_location": item["dark_store"],
                    "quantity_to_move": max(1, demand - current_stock),
                    "estimated_cost_saving": round(max(0, (demand - current_stock) * 8.5), 2),
                    "expected_delivery_improvement": f"{min(35, 10 + (demand - current_stock) * 2)}%",
                    "reason": "Stock below daily demand, move from warehouse to dark store.",
                }
            )
        elif current_stock > 2 * demand:
            recommendations.append(
                {
                    "id": item["id"],
                    "sku": item["sku"],
                    "product_name": item["name"],
                    "current_location": item["warehouse"],
                    "recommended_location": item["fulfilment_centre"],
                    "quantity_to_move": max(1, current_stock - (2 * demand)),
                    "estimated_cost_saving": round(max(0, (current_stock - (2 * demand)) * 3.2), 2),
                    "expected_delivery_improvement": f"{min(25, 5 + (current_stock - (2 * demand)) // 2)}%",
                    "reason": "Excess stock above target threshold, shift to fulfilment centre.",
                }
            )

    return recommendations


def calculate_metrics(products: List[Dict[str, Any]]) -> Dict[str, Any]:
    total_inventory = sum(item["current_stock"] for item in products)
    total_demand = sum(item["daily_demand"] for item in products)
    low_stock = sum(1 for item in products if item["current_stock"] < item["daily_demand"])
    excess_stock = sum(1 for item in products if item["current_stock"] > 2 * item["daily_demand"])
    holding_cost = round(sum(item["current_stock"] * 1.8 + item["daily_demand"] * 0.7 for item in products), 2)
    transfer_cost = round(sum(max(0, (item["daily_demand"] - item["current_stock"]) * 18.5) for item in products), 2)
    lost_sales = round(sum(max(0, item["daily_demand"] - item["current_stock"]) * 120 for item in products), 2)
    stock_out = round(sum(max(0, item["daily_demand"] - item["current_stock"]) for item in products), 2)

    return {
        "total_inventory": total_inventory,
        "total_demand": total_demand,
        "low_stock_items": low_stock,
        "excess_stock_items": excess_stock,
        "holding_cost": holding_cost,
        "transfer_cost": transfer_cost,
        "lost_sales": lost_sales,
        "stock_out": stock_out,
    }
