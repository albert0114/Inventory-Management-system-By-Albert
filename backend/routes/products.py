from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Product, User

bp = Blueprint('products', __name__, url_prefix='/api/products')

def get_user_org(user_id):
    user = User.query.get(user_id)
    return user.organization_id if user else None

@bp.route('', methods=['GET'])
@jwt_required()
def get_products():
    user_id = get_jwt_identity()
    org_id = get_user_org(user_id)
    products = Product.query.filter_by(organization_id=org_id).all()
    return {'products': [p.to_dict() for p in products]}, 200

@bp.route('', methods=['POST'])
@jwt_required()
def create_product():
    user_id = get_jwt_identity()
    org_id = get_user_org(user_id)
    data = request.get_json()
    
    product = Product(
        organization_id=org_id,
        name=data.get('name'),
        sku=data.get('sku'),
        barcode=data.get('barcode'),
        description=data.get('description'),
        quantity=data.get('quantity', 0),
        unit_price=data.get('unit_price'),
        category=data.get('category')
    )
    db.session.add(product)
    db.session.commit()
    return {'product': product.to_dict()}, 201

@bp.route('/<int:product_id>', methods=['GET'])
@jwt_required()
def get_product(product_id):
    product = Product.query.get(product_id)
    if not product:
        return {'error': 'Product not found'}, 404
    return {'product': product.to_dict()}, 200

@bp.route('/<int:product_id>', methods=['PUT'])
@jwt_required()
def update_product(product_id):
    product = Product.query.get(product_id)
    if not product:
        return {'error': 'Product not found'}, 404
    
    data = request.get_json()
    product.name = data.get('name', product.name)
    product.sku = data.get('sku', product.sku)
    product.quantity = data.get('quantity', product.quantity)
    product.unit_price = data.get('unit_price', product.unit_price)
    
    db.session.commit()
    return {'product': product.to_dict()}, 200

@bp.route('/<int:product_id>', methods=['DELETE'])
@jwt_required()
def delete_product(product_id):
    product = Product.query.get(product_id)
    if not product:
        return {'error': 'Product not found'}, 404
    
    db.session.delete(product)
    db.session.commit()
    return {'message': 'Product deleted'}, 200
