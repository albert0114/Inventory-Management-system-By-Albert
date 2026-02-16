from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

bp = Blueprint('integrations', __name__, url_prefix='/api/integrations')

@bp.route('/stripe/webhook', methods=['POST'])
def stripe_webhook():
    data = request.get_json()
    return {'status': 'received'}, 200

@bp.route('/shopify/sync', methods=['POST'])
@jwt_required()
def shopify_sync():
    return {'message': 'Shopify sync started'}, 200

@bp.route('/quickbooks/sync', methods=['POST'])
@jwt_required()
def quickbooks_sync():
    return {'message': 'QuickBooks sync started'}, 200
