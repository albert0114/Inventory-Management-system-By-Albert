from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Sale, SaleItem, Product, User

bp = Blueprint('sales', __name__, url_prefix='/api/sales')

def get_user_org(user_id):
    user = User.query.get(user_id)
    return user.organization_id if user else None

@bp.route('', methods=['GET'])
@jwt_required()
def get_sales():
    user_id = get_jwt_identity()
    org_id = get_user_org(user_id)
    sales = Sale.query.filter_by(organization_id=org_id).all()
    return {'sales': [s.to_dict() for s in sales]}, 200

@bp.route('', methods=['POST'])
@jwt_required()
def create_sale():
    user_id = get_jwt_identity()
    org_id = get_user_org(user_id)
    data = request.get_json()
    
    sale = Sale(
        organization_id=org_id,
        customer_name=data.get('customer_name'),
        total_amount=data.get('total_amount', 0),
        status='completed'
    )
    db.session.add(sale)
    db.session.flush()
    
    for item in data.get('items', []):
        sale_item = SaleItem(
            sale_id=sale.id,
            product_id=item.get('product_id'),
            quantity=item.get('quantity'),
            unit_price=item.get('unit_price')
        )
        db.session.add(sale_item)
        
        product = Product.query.get(item.get('product_id'))
        product.quantity -= item.get('quantity')
    
    db.session.commit()
    return {'sale': sale.to_dict()}, 201
