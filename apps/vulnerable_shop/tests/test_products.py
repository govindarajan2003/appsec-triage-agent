from fastapi.testclient import TestClient
from app.main import app
from app.services.products import list_products, get_product_by_id

client = TestClient(app=app)

def test_product_api():
    response = client.get("/products")
    assert response.status_code == 200
    assert response.json() == [{"id":1,"name":"Keyboard","price":1500},{"id":2,"name":"Mouse","price":500}]

def test_product_service():
    products_list = list_products()
    assert products_list == [{"id":1,"name":"Keyboard","price":1500},{"id":2,"name":"Mouse","price":500}]

def test_get_existing_product_api():
    response = client.get("/products/1")
    assert response.json() == {"id": 1, "name": "Keyboard", "price": 1500 }
    assert response.status_code == 200

def test_get_invalid_product_api():
    response = client.get("/products/999999")
    assert response.status_code == 404

def test_get_product_service_found():
    product =  get_product_by_id(1)
    assert product == {"id": 1, "name": "Keyboard", "price": 1500 }

def test_get_product_service_missing():
    product = get_product_by_id(9999)
    assert product is None

def test_get_invalid_product_id():
    response = client.get("/products/abc")
    assert response.status_code == 422

def test_product_id_zero():
    response = client.get("/products/0")
    assert response.status_code == 422

def test_product_id_negative():
    response = client.get("/products/-1")
    assert response.status_code == 422

def test_missing_product_error_detail():
    response = client.get("/products/9999")
    assert response.status_code == 404
    assert response.json() == {
        "detail": "Product with id 9999 not found"
    }