from flask import Blueprint, request, jsonify
from db.db import execute_query

user_bp = Blueprint('user', __name__)

@user_bp.route('/user', method=['POST'])
def register_user():
    data = request.json
    name = data.get('name')
    email = data.get('email')
    carrer_area = data.get('carrer_area')
    availability = data.get('availability')

    query = '''
        INSERT INTO users (name, email, carrer_area, availability)
        VALUES (:name, :email, :carrer_area, :availability)
        RETURNING id;
    '''

    user_id = execute_query(
        query,
        {'name': name, 'email': email, 'carrer_area': carrer_area, 'availability': availability},
        fetch=True
    )

    return jsonify({'message': 'User registred', 'user_id': user_id[0][0]})