"""
Load steps for BDD tests
Loads background data into the database before each scenario
"""
import json
import requests
from behave import given

BASE_URL = "http://localhost:5000"  # Update with your service URL

@given('the following products exist in the system')
def step_impl(context):
    """Load products into the system via API"""
    # Clear existing products first
    # Assuming we have a way to clean up via API or direct DB access
    
    # Loop through the table in the feature file
    for row in context.table:
        product_data = {
            "name": row["name"],
            "description": row["description"],
            "price": float(row["price"]),
            "available": row["available"].lower() == "true",
            "category": row["category"].upper()
        }
        
        # Make POST request to create product
        response = requests.post(
            f"{BASE_URL}/products",
            json=product_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code != 201:
            raise Exception(f"Failed to create product: {response.text}")
        
        # Store the created product for later use
        if not hasattr(context, "products"):
            context.products = []
        context.products.append(response.json())

@given('I am on the product management page')
def step_impl(context):
    """Navigate to the product management page"""
    context.driver.get(f"{BASE_URL}/ui/products")

@given('I am on the homepage')
def step_impl(context):
    """Navigate to the homepage"""
    context.driver.get(BASE_URL)