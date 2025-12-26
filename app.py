from flask import Flask, render_template, jsonify, request
import os
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()

app = Flask(__name__)

# Получаем переменные окружения
APP_NAME = os.getenv('APP_NAME', 'DevOps Application')
APP_VERSION = os.getenv('APP_VERSION', '1.0.0')
DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
PORT = int(os.getenv('PORT', 5000))
HOST = os.getenv('HOST', '0.0.0.0')

@app.route('/')
def index():
    """Главная страница"""
    return render_template('index.html', app_name=APP_NAME, version=APP_VERSION)

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'app_name': APP_NAME,
        'version': APP_VERSION
    })

@app.route('/api/info')
def info():
    """Информация о приложении"""
    return jsonify({
        'app_name': APP_NAME,
        'version': APP_VERSION,
        'host': HOST,
        'port': PORT,
        'debug': DEBUG
    })

@app.route('/api/calculate', methods=['POST'])
def calculate():
    """Простой API для тестирования"""
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    a = data.get('a', 0)
    b = data.get('b', 0)
    operation = data.get('operation', 'add')
    
    try:
        if operation == 'add':
            result = a + b
        elif operation == 'subtract':
            result = a - b
        elif operation == 'multiply':
            result = a * b
        elif operation == 'divide':
            if b == 0:
                return jsonify({'error': 'Division by zero'}), 400
            result = a / b
        else:
            return jsonify({'error': 'Invalid operation'}), 400
        
        return jsonify({
            'result': result,
            'operation': operation,
            'a': a,
            'b': b
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host=HOST, port=PORT, debug=DEBUG)

