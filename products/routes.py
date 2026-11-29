from flask import Blueprint, jsonify, render_template, request
from db import db
from models import Product

products_bp = Blueprint('products', __name__)

@products_bp.route('/products', methods=['GET'])
def products():
    return render_template("products.html")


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