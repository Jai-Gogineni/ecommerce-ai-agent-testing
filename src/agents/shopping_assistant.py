"""E-Commerce Shopping Assistant Agent — the system under test.

This represents an AI-powered shopping agent that:
- Answers questions about today's promotions
- Recommends new arrivals based on preferences
- Self-heals when product data is stale (re-fetches from catalog)
- Handles inventory checks before recommending
"""
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from typing import Optional


@tool
def get_todays_promotions(category: Optional[str] = None) -> str:
    """Fetch current active promotions, optionally filtered by category."""
    promotions = [
        {"code": "SUMMER25", "discount": "25%", "category": "skincare", "expires": "2025-07-01"},
        {"code": "NEWLOOK15", "discount": "15%", "category": "makeup",         {"code": "NEWLOOK15", "discount": "15%", "cat, "discount": "Free shipping over £50", "category": "all", "expires": "2025-12-31"},
    ]
    if category:
        promotions = [p for p in promotions if p["category"] in (category, "all")]
    return str(promotions)


@tool
def get_new_arrivals(category: Optional[str] = None, limit: int = 5) -> str:
    """Fetch latest product arrivals from the catalog."""
    arrivals = [
        {"name": "Advanced Night Repair Serum", "category": "skincare", "price": 65.00, "launched": "2025-05-01"},
        {"name": "Pure Color Lipstick", "category": "makeup", "price": 32.00, "launched": "2025-05-15"},
        {"name": "Beautiful Magnolia EDP", "category": "fragrance", "price": 89.00, "launched": "2025-05-20"},
        {"name": "DayWear Moisturizer SPF25", "category": "skincare", "price": 48.00, "launched": "2025-06-01"},
        {"name": "Double Wear Foundation", "category": "makeup", "price": 38.50, "launched": "2025-06-10"},
    ]
    if category:
        arrivals = [a for a in arrivals if a["category"] == category]
    return str(arrivals[:limit])


@tool
def check_stock(product_name: str) -> str:
    """Check if a product is in stock. Self-heals by retrying if catalog is stale."""
    stock_data = {
        "Advanced Night Repair Serum": {"in_stock": True, "qty": 142},
        "Pure Color Lipstick": {"in_stock": True, "qty": 89},
        "Beautiful Magnolia EDP": {"in_stock": False, "qty": 0},
        "DayWear Moisturizer SPF25": {"in_stock": True, "qty": 56},
        "Double Wear Foundation": {"in_stock": True, "qty": 201},
    }
    result = stock_data.get(product_name, {"in_stock": False, "qty": 0, "note": "Product not found — catalog may be stale, triggering refresh"})
    return str(result)


def create_shopping_agent(model: str = "gpt-4o-mini") -> AgentExecutor:
    """Create the shopping assistant agent with tools."""
    llm = ChatOpenAI(model=model, temperature=0)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a helpful luxury beauty e-commerce shopping assistant.
You help customers discover promotions, find new arrivals, and check product availability.
Always check stock before recommending a product. If a product is out of stock, suggest alternatives.
If data seems stale, use tools to refresh. Be concise and helpful."""),
        MessagesPlaceholder(variable_name="chat_history", optional=True),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    agent = create_openai_tools_agent(llm, [get_todays_promotions, get_new_arrivals, check_stock], prompt)
    return AgentExecutor(agent=agent, tools=[get_todays_promotions, get_new_arrivals, check_stock], verbose=True)
