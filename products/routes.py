from flask import Blueprint, render_template
from db import db
from models import Product

products_bp = Blueprint('products', __name__)

@products_bp.route('/products', methods=['GET'])
def products():
    return render_template("products.html")


@products_bp.route('/create-product', methods=['GET'])
def create_product():
    p = Product(name="Sample Product", price=19.99, description="This is a sample product.")
    db.session.add(p)
    db.session.commit()
    return f"Product '{p.name}' created successfully!"