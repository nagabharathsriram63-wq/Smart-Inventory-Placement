"""Database helpers for the inventory dashboard project.

This module supports both a MySQL-backed inventory store and an in-memory
fallback dataset for local demos.
"""

import os
from typing import Any, Dict, List

try:
    import pymysql
    from pymysql.cursors import DictCursor
except ImportError:
    pymysql = None  # type: ignore
    DictCursor = dict  # type: ignore

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "127.0.0.1"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", ""),
    "password": os.getenv("DB_PASSWORD", ""),
    "db": os.getenv("DB_NAME", "inventory_hackathon"),
    "charset": "utf8mb4",
    "cursorclass": DictCursor,
    "autocommit": True,
}


def get_db_connection():
    if pymysql is None or not DB_CONFIG["user"]:
        return None

    try:
        return pymysql.connect(**DB_CONFIG)
    except Exception:
        return None


def get_sample_products() -> List[Dict[str, Any]]:
    products = [
        {
            "id": 1,
            "sku": "SKU-1001",
            "name": "Noise Headphones",
            "category": "Electronics",
            "warehouse": "WH-01",
            "fulfilment_centre": "FC-01",
            "dark_store": "DS-01",
            "seller_inventory": "SI-01",
            "current_stock": 28,
            "daily_demand": 14,
            "safety_stock": 10,
            "status": "Healthy",
        },
        {
            "id": 2,
            "sku": "SKU-1002",
            "name": "Basmati Rice 5kg",
            "category": "Grocery",
            "warehouse": "WH-02",
            "fulfilment_centre": "FC-01",
            "dark_store": "DS-02",
            "seller_inventory": "SI-02",
            "current_stock": 9,
            "daily_demand": 15,
            "safety_stock": 8,
            "status": "Low Stock",
        },
        {
            "id": 3,
            "sku": "SKU-1003",
            "name": "Detergent Powder",
            "category": "Household",
            "warehouse": "WH-03",
            "fulfilment_centre": "FC-02",
            "dark_store": "DS-03",
            "seller_inventory": "SI-03",
            "current_stock": 40,
            "daily_demand": 12,
            "safety_stock": 10,
            "status": "Excess",
        },
    ]

    for index in range(4, 51):
        products.append(
            {
                "id": index,
                "sku": f"SKU-{1000 + index}",
                "name": f"Product {index}",
                "category": ["Electronics", "Grocery", "Household", "Fashion"][index % 4],
                "warehouse": ["WH-01", "WH-02", "WH-03", "WH-04"][index % 4],
                "fulfilment_centre": ["FC-01", "FC-02"][index % 2],
                "dark_store": ["DS-01", "DS-02", "DS-03", "DS-04", "DS-05", "DS-06", "DS-07", "DS-08"][index % 8],
                "seller_inventory": f"SI-{index:03d}",
                "current_stock": 5 + (index * 2) % 30,
                "daily_demand": 4 + (index % 10),
                "safety_stock": 4 + (index % 6),
                "status": "Healthy",
            }
        )
    return products


PRODUCTS = get_sample_products()


def _build_inventory_item(row: Dict[str, Any]) -> Dict[str, Any]:
    current_location = row.get("location_code") or ""
    location_type = (row.get("location_type") or "").lower()

    return {
        "id": row["inventory_id"],
        "sku": row["sku"],
        "name": row["product_name"],
        "category": row["category"],
        "warehouse": current_location if location_type == "warehouse" else "",
        "fulfilment_centre": current_location if location_type == "fulfilment centre" else "",
        "dark_store": current_location if location_type == "dark store" else "",
        "seller_inventory": row.get("seller_inventory") or "",
        "current_stock": row["current_stock"],
        "daily_demand": row["daily_demand"],
        "safety_stock": row["safety_stock"],
        "status": row.get("status") or "Healthy",
    }


def _update_inventory_item_in_memory(sku: str, current_stock: int) -> Dict[str, Any]:
    for item in PRODUCTS:
        if item["sku"] == sku:
            item["current_stock"] = current_stock
            item["status"] = "Healthy" if current_stock >= item["daily_demand"] else "Low Stock"
            return item
    return {}


def get_inventory_data() -> List[Dict[str, Any]]:
    connection = get_db_connection()
    if connection is None:
        return PRODUCTS

    query = """
        SELECT
            inv.id AS inventory_id,
            p.id AS product_id,
            p.sku,
            p.product_name,
            p.category,
            inv.current_stock,
            inv.daily_demand,
            inv.safety_stock,
            inv.status,
            inv.seller_inventory,
            loc.location_code,
            loc.location_type
        FROM Inventory inv
        JOIN Products p ON p.id = inv.product_id
        LEFT JOIN Locations loc ON loc.id = inv.current_location_id
        ORDER BY p.sku
    """

    with connection.cursor() as cursor:
        cursor.execute(query)
        rows = cursor.fetchall()
    connection.close()

    return [_build_inventory_item(row) for row in rows]


def update_inventory_item(sku: str, current_stock: int) -> Dict[str, Any]:
    connection = get_db_connection()
    if connection is None:
        return _update_inventory_item_in_memory(sku, current_stock)

    select_query = """
        SELECT inv.id AS inventory_id, inv.product_id, inv.daily_demand
        FROM Inventory inv
        JOIN Products p ON p.id = inv.product_id
        WHERE p.sku = %s
        LIMIT 1
    """

    with connection.cursor() as cursor:
        cursor.execute(select_query, (sku,))
        row = cursor.fetchone()

        if not row:
            connection.close()
            return {}

        status = "Healthy" if current_stock >= row["daily_demand"] else "Low Stock"
        update_query = """
            UPDATE Inventory
            SET current_stock = %s, status = %s
            WHERE id = %s
        """
        cursor.execute(update_query, (current_stock, status, row["inventory_id"]))
        connection.commit()

        fetch_query = """
            SELECT
                inv.id AS inventory_id,
                p.id AS product_id,
                p.sku,
                p.product_name,
                p.category,
                inv.current_stock,
                inv.daily_demand,
                inv.safety_stock,
                inv.status,
                inv.seller_inventory,
                loc.location_code,
                loc.location_type
            FROM Inventory inv
            JOIN Products p ON p.id = inv.product_id
            LEFT JOIN Locations loc ON loc.id = inv.current_location_id
            WHERE inv.id = %s
        """
        cursor.execute(fetch_query, (row["inventory_id"],))
        updated = cursor.fetchone()

    connection.close()
    return _build_inventory_item(updated) if updated else {}


def record_transfer(transfer_data: Dict[str, Any]) -> bool:
    connection = get_db_connection()
    if connection is None:
        return False

    sku = transfer_data.get("sku")
    product_id = transfer_data.get("product_id")
    if sku and not product_id:
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM Products WHERE sku = %s LIMIT 1", (sku,))
            row = cursor.fetchone()
            product_id = row["id"] if row else None

    if not product_id:
        connection.close()
        return False

    with connection.cursor() as cursor:
        insert_query = """
            INSERT INTO Transfers (product_id, from_location, to_location, quantity, transfer_cost)
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(
            insert_query,
            (
                product_id,
                transfer_data.get("from_location", "UNKNOWN"),
                transfer_data.get("to_location", "UNKNOWN"),
                transfer_data.get("quantity", 0),
                transfer_data.get("transfer_cost", 0.0),
            ),
        )
        connection.commit()

    connection.close()
    return True
