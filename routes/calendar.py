from flask import Blueprint, request, jsonify
from db.db import execute_query

calender_bp = Blueprint('calender', __name__)

@calender_bp.route('/calender', methods=['POST'])
def add_task():
    data = request.json
    user_id = data.get('user_id')
    activity = data.get('activity')
    scheduled_at = data.get('scheduled_at')

    query = '''
        INSERT INTO tasks (user_id, activity, scheduled_at)
        VALUES (:user_id, :activity, :scheduled_at)
        RETURNING id;
    '''

    task_id = execute_query(
        query,
        {'user_id': user_id, 'activity': activity, 'scheduled_at': scheduled_at},
        fetch=True
    )

    return jsonify({'message': 'Task added', 'task_id': task_id[0][0]})