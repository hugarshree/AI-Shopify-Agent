import re

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class QuestionRequest(BaseModel):
    store_id: str
    question: str

@app.post("/ask")
def ask_question(payload: QuestionRequest):
    question = payload.question.lower()

    # STEP 1: Intent detection
    if "inventory" in question or "stock" in question:
        intent = "inventory"
    elif "sales" in question or "revenue" in question:
        intent = "sales"
    elif "customer" in question or "users" in question:
        intent = "customer"
    else:
        intent = "unknown"

    if intent == "unknown":
        return {
        "intent": intent,
        "shopifyql": "N/A",
        "answer": "Can you clarify whether you're asking about sales, inventory, or customers?",
        "confidence": "low"
    }



    days = extract_days(question)    

    # STEP 2: Generate ShopifyQL (mock)
    shopifyql = generate_shopifyql(intent, days)

    # STEP 3: Execute query (mocked data)
    data = execute_shopify_query(intent, days)

    # STEP 4: Explain results
    answer = explain_result(intent, data, days)

    return {
        "intent": intent,
        "shopifyql": shopifyql,
        "answer": answer,
        "confidence": "medium"
    }
def generate_shopifyql(intent):
    if intent == "inventory":
        return """
        FROM inventory_levels
        SHOW available
        GROUP BY product_title
        """
    elif intent == "sales":
        return """
        FROM orders
        SHOW sum(quantity)
        GROUP BY product_title
        """
    else:
        return "N/A"


def execute_shopify_query(intent):
    # Mocked Shopify response
    if intent == "inventory":
        return {
            "avg_daily_sales": 10,
            "current_stock": 40
        }
    elif intent == "sales":
        return {
            "top_products": ["Product A", "Product B"]
        }
    return {}


def explain_result(intent, data):
    if intent == "inventory":
        reorder_qty = 70 - data["current_stock"]
        return (
            f"Based on recent sales of about {data['avg_daily_sales']} units per day, "
            f"you should reorder approximately {reorder_qty} units to avoid stockouts."
        )
    elif intent == "sales":
        return f"Your top selling products are {', '.join(data['top_products'])}."
    else:
        return "I need more information to answer this question."
    
def extract_days(question: str) -> int:
    match = re.search(r"(\d+)\s*(day|days|week|weeks)", question)
    if match:
        number = int(match.group(1))
        unit = match.group(2)
        return number * 7 if "week" in unit else number
    return 7  # default
