def list_products() -> list[dict]:
    data = [
        {"id":1,"name":"Keyboard", "price":1500},
        {"id":2,"name":"Mouse", "price":500}
    ]
    return data

def get_product_by_id(product_id:int) -> dict[str, str | int] | None:
    products = list_products()
    for product in products:
        if product["id"] == product_id:
            return product
    return None 
