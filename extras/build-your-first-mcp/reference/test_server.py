"""Checks for the Corner Basket MCP server. Run with: python -m pytest"""

import pytest

import server


@pytest.fixture(autouse=True)
def empty_cart():
    server.cart.clear()


def test_search_finds_matches():
    names = [p["name"] for p in server.search_products("eggs")]
    assert names == ["Large eggs, dozen"]


def test_search_with_no_match_returns_nothing():
    assert server.search_products("caviar") == []


def test_add_to_cart_and_view_total():
    server.add_to_cart("p4", 2)
    cart = server.view_cart()
    assert cart["items"] == [{"name": "Large eggs, dozen", "quantity": 2, "line_total": 9.98}]
    assert cart["total"] == 9.98


def test_out_of_stock_cant_be_added():
    assert "error" in server.add_to_cart("p3")
    assert server.view_cart()["items"] == []


def test_quantity_is_capped():
    assert "error" in server.add_to_cart("p1", 50)


def test_checkout_link_never_pays():
    server.add_to_cart("p7")
    result = server.get_checkout_link()
    assert result["checkout_url"].startswith("https://")
    assert "Nothing has been charged" in result["note"]
