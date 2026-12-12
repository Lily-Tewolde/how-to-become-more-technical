"""Corner Basket: a tiny MCP server for a made-up grocery store.

It lets Claude search products, add them to a cart, see the cart and get a
checkout link. It never pays for anything. The products come from
products.json, and the cart only lives while the server is running.
"""

import json
from pathlib import Path

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

PRODUCTS = json.loads((Path(__file__).parent / "products.json").read_text())
MAX_QUANTITY = 10

mcp = MCPServer(
    "corner-basket",
    instructions=(
        "Tools for shopping at Corner Basket, a made-up grocery store. "
        "Always tell the person what you're about to add before adding it. "
        "These tools never pay. Checkout happens on the store's site."
    ),
)

cart: dict[str, int] = {}


def _find(product_id: str) -> dict | None:
    return next((p for p in PRODUCTS if p["id"] == product_id), None)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True))
def search_products(query: str) -> list[dict]:
    """Search Corner Basket's products by name, like "eggs" or "pasta".

    Returns each match's id, name, price and whether it's in stock.
    """
    words = query.lower().split()
    return [
        {"id": p["id"], "name": p["name"], "price": p["price"], "in_stock": p["in_stock"]}
        for p in PRODUCTS
        if all(w in p["name"].lower() for w in words)
    ]


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False))
def add_to_cart(product_id: str, quantity: int = 1) -> dict:
    """Add a product to the cart, using the id from search_products.

    Quantity is between 1 and 10. Out-of-stock products can't be added.
    """
    product = _find(product_id)
    if product is None:
        return {"error": f"No product with id {product_id}. Search first to get the id."}
    if not product["in_stock"]:
        return {"error": f"{product['name']} is out of stock."}
    if not 1 <= quantity <= MAX_QUANTITY:
        return {"error": f"Quantity has to be between 1 and {MAX_QUANTITY}."}
    cart[product_id] = min(cart.get(product_id, 0) + quantity, MAX_QUANTITY)
    return {"added": product["name"], "quantity_in_cart": cart[product_id]}


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True))
def view_cart() -> dict:
    """Show what's in the cart and the total before tax."""
    items = []
    for product_id, quantity in cart.items():
        product = _find(product_id)
        items.append({
            "name": product["name"],
            "quantity": quantity,
            "line_total": round(product["price"] * quantity, 2),
        })
    return {"items": items, "total": round(sum(i["line_total"] for i in items), 2)}


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True))
def get_checkout_link() -> dict:
    """Get a link to finish checkout yourself. This tool never pays."""
    if not cart:
        return {"error": "The cart is empty."}
    return {
        "checkout_url": "https://corner-basket.example/checkout",
        "note": "Open this link to review your cart and pay. Nothing has been charged.",
    }


if __name__ == "__main__":
    mcp.run()
