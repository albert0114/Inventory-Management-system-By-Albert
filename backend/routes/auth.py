from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Organization
from functools import wraps

bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    org_name = data.get('organization_name')
    email = data.get('email')
    password = data.get('password')
    
    if User.query.filter_by(email=email).first():
        return {'error': 'Email already exists'}, 400
    
    org = Organization(name=org_name)
    db.session.add(org)
    db.session.commit()
    
    user = User(
        organization_id=org.id,
        email=email,
        password=generate_password_hash(password),
        role='admin'
    )
    db.session.add(user)
    db.session.commit()
    
    access_token = create_access_token(identity=user.id)
    return {'access_token': access_token, 'user_id': user.id}, 201

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    
    user = User.query.filter_by(email=email).first()
    
    if not user or not check_password_hash(user.password, password):
        return {'error': 'Invalid credentials'}, 401
    
    access_token = create_access_token(identity=user.id)
    return {'access_token': access_token, 'user_id': user.id, 'organization_id': user.organization_id}, 200
