from flask import Flask
from routes.chat import chat_bp
from routes.jobs import jobs_bp
from routes.calendar import calender_bp
from routes.user import user_bp

app = Flask(__name__)

# Register blueprints
app.register_blueprint(chat_bp)
app.register_blueprint(jobs_bp)
app.register_blueprint(calender_bp)
app.register_blueprint(user_bp)

@app.route('/')
def home():
    return {'message': 'Carrer Agent API is running'}

if __name__ == '__name__':
    app.run(debug=True)