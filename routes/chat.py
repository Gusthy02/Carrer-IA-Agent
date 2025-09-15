from flask import Blueprint, request, jsonify

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')

    # Simple itent simulation
    if 'job' in user_message.lower():
        response = 'I can help you find job opportunities. Please tell me your career area.'
    elif 'calender' in user_message.lower() or 'schedule' in user_message.lower():
        response = 'Sure, you can add a new task by sending it to /calendar.'
    else:
        response = 'I am your career assistant. You can ask me about jobs, schedules, or career tips.'

    return jsonify({'resonse': response})