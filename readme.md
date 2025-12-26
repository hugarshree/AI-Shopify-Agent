Introduction

AI Shopify Agent is a Python-based assistant that helps store owners understand their store performance.
It can classify user questions into categories like sales, inventory, or customers, ask for clarification if the question is ambiguous, and provide mocked ShopifyQL responses along with a confidence score.

Working

User sends a question via the API endpoint /ask.

The AI agent detects the intent of the question: sales, inventory, or customer.

If the question is ambiguous, the agent asks for clarification.

For known intents, it generates a mock ShopifyQL query and prepares a business-friendly answer.

The response includes:

intent (detected category)

shopifyql (mock query)

answer (explanation in simple language)

confidence (high for known, low for unknown)

Example Response

Ambiguous question:

{
  "intent": "unknown",
  "shopifyql": "N/A",
  "answer": "Can you clarify whether you're asking about sales, inventory, or customers?",
  "confidence": "low"
}


Known intent:

{
  "intent": "sales",
  "shopifyql": "SELECT * FROM sales LIMIT 5",
  "answer": "Here is some information about sales.",
  "confidence": "high"
}


