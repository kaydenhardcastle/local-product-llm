
import json

def load_products():
    with open("products.json", "r") as file:
        data = json.load(file)

    return data["products"]


def search_products(query):
    products = load_products()
    query = query.lower()

    return [
        p for p in products
        if query in p["name"].lower()
        or query in p["category"].lower()
        or query in p["brand"].lower()
        or query in p["model_number"].lower()
    ]


def get_price_range(category):
    products = search_products(category)

    if not products:
        return None

    prices = [p["price"] for p in products]

    return {
        "minimum": min(prices),
        "maximum": max(prices),
        "count": len(prices)
    }


def get_model_number(product_name):
    products = search_products(product_name)

    if not products:
        return None

    return products[0]["model_number"]


def get_average_price(category):
    products = search_products(category)

    if not products:
        return None

    prices = [p["price"] for p in products]

    return sum(prices) / len(prices)


def get_inventory(product_name):
    products = search_products(product_name)

    if not products:
        return None

    return [
        {
            "name": p["name"],
            "quantity": p["quantity_in_stock"]
        }
        for p in products
    ]
