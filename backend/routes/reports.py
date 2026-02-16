from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Sale, Purchase, Product, User
from sqlalchemy import func

bp = Blueprint('reports', __name__, url_prefix='/api/reports')

def get_user_org(user_id):
    user = User.query.get(user_id)
    return user.organization_id if user else None

@bp.route('/dashboard', methods=['GET'])
@jwt_required()
def dashboard():
    user_id = get_jwt_identity()
    org_id = get_user_org(user_id)
    
    total_sales = db.session.query(func.sum(Sale.total_amount)).filter_by(organization_id=org_id).scalar() or 0
    total_purchases = db.session.query(func.sum(Purchase.total_amount)).filter_by(organization_id=org_id).scalar() or 0
    total_products = Product.query.filter_by(organization_id=org_id).count()
    low_stock = Product.query.filter_by(organization_id=org_id).filter(Product.quantity < 10).count()
    
    return {
        'total_sales': total_sales,
        'total_purchases': total_purchases,
        'total_products': total_products,
        'low_stock_items': low_stock
    }, 200

@bp.route('/sales-summary', methods=['GET'])
@jwt_required()
def sales_summary():
    user_id = get_jwt_identity()
    org_id = get_user_org(user_id)
    
    sales = Sale.query.filter_by(organization_id=org_id).all()
    return {'sales': [s.to_dict() for s in sales]}, 200
