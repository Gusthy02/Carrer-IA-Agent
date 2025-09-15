from flask import Blueprint, request, jsonify

jobs_bp = Blueprint('jobs', __name__)

# Mock job search
@jobs_bp.route('/jobs', methods=['GET'])
def get_jobs():
    area = request.args.get('area', 'general')
    
    jobs = [
        {'title': 'Evironmental Analyst', 'company': 'GreenTech', 'link': 'http://example.com/job1', 'area': 'environment'},
        {'title': 'Data Scientyst', 'company': 'TechCorp', 'link': 'http://example.com/job2', 'area': 'IT'}
    ]

    filtered = [job for job in jobs if area.lower() in job['area'].lower()]
    
    return jsonify(filtered or jobs)