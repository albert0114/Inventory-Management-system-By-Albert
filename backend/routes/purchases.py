from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Purchase, PurchaseItem, Product, User

bp = Blueprint('purchases', __name__, url_prefix='/api/purchases')

def get_user_org(user_id):
    user = User.query.get(user_id)
    return user.organization_id if user else None

@bp.route('', methods=['GET'])
@jwt_required()
def get_purchases():
    user_id = get_jwt_identity()
    org_id = get_user_org(user_id)
    purchases = Purchase.query.filter_by(organization_id=org_id).all()
    return {'purchases': [p.to_dict() for p in purchases]}, 200

@bp.route('', methods=['POST'])
@jwt_required()
def create_purchase():
    user_id = get_jwt_identity()
    org_id = get_user_org(user_id)
    data = request.get_json()
    
    purchase = Purchase(
        organization_id=org_id,
        supplier_id=data.get('supplier_id'),
        total_amount=data.get('total_amount', 0),
        status='pending'
    )
    db.session.add(purchase)
    db.session.flush()
    
    for item in data.get('items', []):
        purchase_item = PurchaseItem(
            purchase_id=purchase.id,
            product_id=item.get('product_id'),
            quantity=item.get('quantity'),
            unit_price=item.get('unit_price')
        )
        db.session.add(purchase_item)
        
        product = Product.query.get(item.get('product_id'))
        product.quantity += item.get('quantity')
    
    db.session.commit()
    return {'purchase': purchase.to_dict()}, 201
