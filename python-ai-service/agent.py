# agent.py

from shopify_mock import fetch_inventory, fetch_sales_last_30_days

def detect_intent(question: str) -> str:
    q = question.lower()
    if "stock" in q or "inventory" in q or "reorder" in q:
        return "inventory"
    if "top" in q or "selling" in q or "sales" in q:
        return "sales"
    if "customer" in q or "repeat" in q:
        return "customers"
    return "unknown"


def generate_shopifyql(intent: str) -> str:
    if intent == "inventory":
        return "FROM inventory_levels SHOW product_title, available_quantity"
    if intent == "sales":
        return "FROM orders SHOW product_title, SUM(quantity)"
    return "N/A"


def explain_inventory_risk():
    inventory = fetch_inventory()
    sales = fetch_sales_last_30_days()

    insights = []

    for product, stock in inventory.items():
        daily_sales = sales.get(product, 0) / 30
        if daily_sales == 0:
            continue

        days_left = stock / daily_sales

        if days_left < 7:
            insights.append(product)

    if not insights:
        return "No products are at immediate risk of stockout."

    return (
        f"The following products may go out of stock within 7 days: "
        + ", ".join(insights)
    )


def run_agent(question: str):
    intent = detect_intent(question)
    shopifyql = generate_shopifyql(intent)

    if intent == "inventory":
        answer = explain_inventory_risk()
    else:
        answer = "This question type is not fully implemented yet."

    return {
        "intent": intent,
        "shopifyql": shopifyql,
        "answer": answer,
        "confidence": "medium"
    }
