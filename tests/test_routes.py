"""
Product API Route Tests
"""
import json
from decimal import Decimal
from unittest.mock import patch
import pytest
from service import app
from service.models import Product, Category, db
from .factories import ProductFactory

@pytest.fixture
def client():
    """Test client fixture"""
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.app_context().push()
    db.create_all()
    
    with app.test_client() as client:
        yield client
    
    db.session.remove()
    db.drop_all()

def _create_products(count):
    """Helper to create products"""
    products = []
    for _ in range(count):
        product = ProductFactory()
        product.create()
        products.append(product)
    return products

def test_read_product(client):
    """It should read a product"""
    product = ProductFactory()
    product.create()
    
    response = client.get(f"/products/{product.id}")
    assert response.status_code == 200
    data = response.get_json()
    assert data["id"] == product.id
    assert data["name"] == product.name
    assert data["description"] == product.description
    assert data["price"] == str(product.price)
    assert data["available"] == product.available
    assert data["category"] == product.category.name

def test_read_product_not_found(client):
    """It should return 404 when product not found"""
    response = client.get("/products/99999")
    assert response.status_code == 404
    data = response.get_json()
    assert "not found" in data["message"].lower()

def test_update_product(client):
    """It should update a product"""
    product = ProductFactory()
    product.create()
    
    update_data = {
        "name": "Updated Product",
        "description": "Updated Description",
        "price": "999.99",
        "available": False,
        "category": "CLOTHS"
    }
    
    response = client.put(
        f"/products/{product.id}",
        data=json.dumps(update_data),
        content_type="application/json"
    )
    assert response.status_code == 200
    data = response.get_json()
    assert data["name"] == "Updated Product"
    assert data["price"] == "999.99"
    assert data["available"] is False
    
    # Verify in database
    updated = Product.find(product.id)
    assert updated.name == "Updated Product"
    assert updated.category == Category.CLOTHS

def test_update_product_not_found(client):
    """It should return 404 when updating non-existent product"""
    update_data = {"name": "Updated Product"}
    response = client.put(
        "/products/99999",
        data=json.dumps(update_data),
        content_type="application/json"
    )
    assert response.status_code == 404

def test_delete_product(client):
    """It should delete a product"""
    product = ProductFactory()
    product.create()
    
    response = client.delete(f"/products/{product.id}")
    assert response.status_code == 204
    
    # Verify it's gone
    assert Product.find(product.id) is None

def test_delete_product_not_found(client):
    """It should return 404 when deleting non-existent product"""
    response = client.delete("/products/99999")
    assert response.status_code == 404

def test_list_all_products(client):
    """It should list all products"""
    _create_products(5)
    
    response = client.get("/products")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) >= 5

def test_list_products_by_name(client):
    """It should list products by name"""
    # Create products with specific names
    product1 = ProductFactory(name="Laptop")
    product2 = ProductFactory(name="Laptop")
    product3 = ProductFactory(name="Desktop")
    product1.create()
    product2.create()
    product3.create()
    
    response = client.get("/products?name=Laptop")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) >= 2
    for product in data:
        assert product["name"] == "Laptop"

def test_list_products_by_category(client):
    """It should list products by category"""
    # Create products with specific categories
    product1 = ProductFactory(category=Category.FOOD)
    product2 = ProductFactory(category=Category.FOOD)
    product3 = ProductFactory(category=Category.CLOTHS)
    product1.create()
    product2.create()
    product3.create()
    
    response = client.get("/products?category=FOOD")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) >= 2
    for product in data:
        assert product["category"] == "FOOD"

def test_list_products_by_availability(client):
    """It should list products by availability"""
    # Create products with specific availability
    product1 = ProductFactory(available=True)
    product2 = ProductFactory(available=True)
    product3 = ProductFactory(available=False)
    product1.create()
    product2.create()
    product3.create()
    
    response = client.get("/products?available=True")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) >= 2
    for product in data:
        assert product["available"] is True

def test_list_products_with_multiple_filters(client):
    """It should list products with multiple filters"""
    product1 = ProductFactory(name="Gaming Laptop", category=Category.TOOLS, available=True)
    product2 = ProductFactory(name="Office Laptop", category=Category.TOOLS, available=True)
    product3 = ProductFactory(name="Gaming Mouse", category=Category.CLOTHS, available=True)
    product1.create()
    product2.create()
    product3.create()
    
    response = client.get("/products?name=Laptop&category=TOOLS&available=True")
    assert response.status_code == 200
    data = response.get_json()
    for product in data:
        assert "Laptop" in product["name"]
        assert product["category"] == "TOOLS"
        assert product["available"] is True

def test_create_product(client):
    """It should create a product"""
    product_data = {
        "name": "New Product",
        "description": "New Description",
        "price": "49.99",
        "available": True,
        "category": "FOOD"
    }
    
    response = client.post(
        "/products",
        data=json.dumps(product_data),
        content_type="application/json"
    )
    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "New Product"
    assert data["price"] == "49.99"
    assert data["category"] == "FOOD"
    
    # Verify in database
    product = Product.find(data["id"])
    assert product is not None
    assert product.name == "New Product"