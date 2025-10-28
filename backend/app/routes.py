from flask import jsonify
from app import app

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok'})

@app.route('/api/analyze', methods=['POST'])
def analyze_data():
    return jsonify({
        'message': 'Analysis endpoint ready',
        'status': 'success'
    })