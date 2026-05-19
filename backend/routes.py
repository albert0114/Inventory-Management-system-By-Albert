from flask import Blueprint, jsonify, request

from extensions import db
from models import Product, Sale


product_bp = Blueprint("products", __name__)
sale_bp = Blueprint("sales", __name__)


@product_bp.route("/", methods=["GET"])
def list_products():
    products = Product.query.all()
    data = [
        {"id": p.id, "name": p.name, "quantity": p.quantity, "price": p.price}
        for p in products
    ]
    return jsonify(data)


@product_bp.route("/add", methods=["POST"])
def add_product():
    data = request.json
    product = Product(
        name=data["name"],
        barcode=data.get("barcode", ""),
        quantity=data.get("quantity", 0),
        price=data.get("price", 0.0),
        cost=data.get("cost", 0.0),
        warehouse=data.get("warehouse", ""),
        organization_id=1,
    )
    db.session.add(product)
    db.session.commit()
    return jsonify({"message": "Product added"}), 201


@sale_bp.route("/sell/<int:product_id>", methods=["POST"])
def sell_product(product_id):
    product = Product.query.get(product_id)
    if product.quantity <= 0:
        return jsonify({"error": "Out of stock"}), 400
    product.quantity -= 1
    sale = Sale(
        product_id=product.id,
        quantity=1,
        total=product.price,
        profit=product.price - product.cost,
        organization_id=1,
    )
    db.session.add(sale)
    db.session.commit()
    return jsonify({"message": "Sale recorded"})
