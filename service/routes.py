"""
Product Service Routes
"""
import logging
from flask import jsonify, request, abort
from flask import current_app as app
from service.models import Product, Category, DataValidationError

logger = logging.getLogger(__name__)

@app.route("/products", methods=["POST"])
def create_products():
    """Creates a product"""
    app.logger.info("Request to create a product")
    check_content_type("application/json")
    
    data = request.get_json()
    product = Product()
    product.deserialize(data)
    product.create()
    
    message = product.serialize()
    location_url = f"/products/{product.id}"
    
    return jsonify(message), 201, {"Location": location_url}

@app.route("/products/<int:product_id>", methods=["GET"])
def read_products(product_id):
    """Reads a product by ID"""
    app.logger.info("Request to read a product with id: %s", product_id)
    
    product = Product.find(product_id)
    if not product:
        abort(404, f"Product with id {product_id} was not found")
    
    return jsonify(product.serialize()), 200

@app.route("/products/<int:product_id>", methods=["PUT"])
def update_products(product_id):
    """Updates a product by ID"""
    app.logger.info("Request to update a product with id: %s", product_id)
    check_content_type("application/json")
    
    product = Product.find(product_id)
    if not product:
        abort(404, f"Product with id {product_id} was not found")
    
    data = request.get_json()
    product.deserialize(data)
    product.id = product_id
    product.update()
    
    return jsonify(product.serialize()), 200

@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_products(product_id):
    """Deletes a product by ID"""
    app.logger.info("Request to delete a product with id: %s", product_id)
    
    product = Product.find(product_id)
    if not product:
        abort(404, f"Product with id {product_id} was not found")
    
    product.delete()
    
    return "", 204

@app.route("/products", methods=["GET"])
def list_products():
    """Lists all products with optional filters"""
    app.logger.info("Request to list products with filters")
    
    # Get query parameters
    name = request.args.get("name")
    category = request.args.get("category")
    available = request.args.get("available")
    
    # Start with all products
    products = []
    
    if name:
        app.logger.info("Filtering by name: %s", name)
        products = Product.find_by_name(name)
    elif category:
        app.logger.info("Filtering by category: %s", category)
        category_enum = getattr(Category, category.upper(), None)
        if category_enum:
            products = Product.find_by_category(category_enum)
        else:
            products = []
    elif available is not None:
        app.logger.info("Filtering by availability: %s", available)
        available_bool = available.lower() == "true"
        products = Product.find_by_availability(available_bool)
    else:
        # No filters, return all
        app.logger.info("No filters, returning all products")
        products = Product.all()
    
    # Serialize the list
    results = [product.serialize() for product in products]
    
    return jsonify(results), 200

@app.route("/products/<int:product_id>/available", methods=["PUT"])
def update_product_availability(product_id):
    """Updates a product's availability status"""
    app.logger.info("Request to update availability for product id: %s", product_id)
    check_content_type("application/json")
    
    product = Product.find(product_id)
    if not product:
        abort(404, f"Product with id {product_id} was not found")
    
    data = request.get_json()
    if "available" not in data:
        abort(400, "Missing 'available' field")
    
    product.available = data["available"]
    product.update()
    
    return jsonify(product.serialize()), 200

def check_content_type(content_type):
    """Helper to check content type"""
    if request.content_type != content_type:
        app.logger.error("Invalid Content-Type: %s", request.content_type)
        abort(415, f"Content-Type must be {content_type}")