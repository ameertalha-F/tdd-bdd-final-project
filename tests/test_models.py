"""
Test cases for Product Model
"""
import logging
import pytest
from decimal import Decimal
from service.models import Product, Category, db
from service.models import DataValidationError
from .factories import ProductFactory

logger = logging.getLogger()
logger.setLevel(logging.INFO)

@pytest.fixture(scope="function")
def setup_database(app):
    """Setup and teardown database for each test"""
    app.app_context().push()
    db.create_all()
    yield db
    db.session.remove()
    db.drop_all()

def test_create_product(setup_database):
    """It should create a product"""
    product = Product(
        name="Test Product",
        description="Test Description",
        price=Decimal("10.99"),
        available=True,
        category=Category.FOOD
    )
    product.create()
    assert product.id is not None
    assert product.name == "Test Product"
    assert product.price == Decimal("10.99")

def test_read_product(setup_database):
    """It should read a product by ID"""
    product = ProductFactory()
    product.create()
    
    found = Product.find(product.id)
    assert found is not None
    assert found.id == product.id
    assert found.name == product.name
    assert found.description == product.description
    assert found.price == product.price
    assert found.available == product.available
    assert found.category == product.category

def test_update_product(setup_database):
    """It should update a product"""
    product = ProductFactory()
    product.create()
    
    # Change the product
    product.name = "Updated Product"
    product.price = Decimal("99.99")
    product.update()
    
    # Retrieve and verify
    updated = Product.find(product.id)
    assert updated.name == "Updated Product"
    assert updated.price == Decimal("99.99")

def test_update_product_with_no_id(setup_database):
    """It should raise error when updating product with no ID"""
    product = ProductFactory()
    product.id = None
    with pytest.raises(DataValidationError) as excinfo:
        product.update()
    assert "Update called with empty ID field" in str(excinfo.value)

def test_delete_product(setup_database):
    """It should delete a product"""
    product = ProductFactory()
    product.create()
    assert Product.find(product.id) is not None
    
    product.delete()
    assert Product.find(product.id) is None

def test_list_all_products(setup_database):
    """It should list all products"""
    # Create 5 products
    for _ in range(5):
        product = ProductFactory()
        product.create()
    
    all_products = Product.all()
    assert len(all_products) >= 5
    assert all(isinstance(p, Product) for p in all_products)

def test_find_by_name(setup_database):
    """It should find products by name"""
    # Create products with specific names
    products = [
        ProductFactory(name="Laptop"),
        ProductFactory(name="Laptop"),
        ProductFactory(name="Desktop")
    ]
    for product in products:
        product.create()
    
    found = Product.find_by_name("Laptop")
    assert len(found) >= 2
    for product in found:
        assert product.name == "Laptop"

def test_find_by_category(setup_database):
    """It should find products by category"""
    # Create products with specific categories
    products = [
        ProductFactory(category=Category.FOOD),
        ProductFactory(category=Category.FOOD),
        ProductFactory(category=Category.CLOTHS)
    ]
    for product in products:
        product.create()
    
    found = Product.find_by_category(Category.FOOD)
    assert len(found) >= 2
    for product in found:
        assert product.category == Category.FOOD

def test_find_by_availability(setup_database):
    """It should find products by availability"""
    # Create products with specific availability
    products = [
        ProductFactory(available=True),
        ProductFactory(available=True),
        ProductFactory(available=False)
    ]
    for product in products:
        product.create()
    
    found = Product.find_by_availability(True)
    assert len(found) >= 2
    for product in found:
        assert product.available is True