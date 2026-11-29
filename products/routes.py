from flask import Blueprint, jsonify, render_template, request
from db import db
from models import Product

products_bp = Blueprint('products', __name__)

@products_bp.route('/products', methods=['GET'])
def products():
    products = Product.query.all()
    return render_template("products.html", products=products)


@products_bp.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    product = Product.query.get_or_404(product_id)
    return jsonify({"id": product.id, "name": product.name, "price": product.price, "description": product.description})

@products_bp.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    product = Product.query.get_or_404(product_id)
    data = request.get_json()
    product.name = data.get('name')
    product.price = data.get('price')
    product.description = data.get('description')
    db.session.commit()
    return jsonify({"message": "Product updated successfully", "product": {"id": product.id, "name": product.name, "price": product.price, "description": product.description}, }), 200


@products_bp.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    return jsonify({"message": "Product deleted successfully"}), 200 



@products_bp.route('/create-product', methods=['POST'])
def create_product():
    #p = Product(name="Sample Product", price=19.99, description="This is a sample product.")
    data = request.get_json()
    name = data.get('name')
    price = data.get('price')
    description = data.get('description')
    p = Product(name=name, price=price, description=description)
    db.session.add(p)
    db.session.commit()
    return jsonify({"message": "Product created successfully", "product": {"id": p.id, "name": p.name, "price": p.price, "description": p.description}}), 201