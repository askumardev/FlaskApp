from flask import Blueprint, render_template

products_bp = Blueprint('products', __name__)

@products_bp.route('/products', methods=['GET'])
def products():
    return render_template("products.html")