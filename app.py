from flask import Flask, render_template, request, jsonify
import json
import os
import uuid

app = Flask(__name__)
DATA_FILE = 'todos.json'

def load_todos():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_todos(todos):
    with open(DATA_FILE, 'w') as f:
        json.dump(todos, f, indent=4)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/todos', methods=['GET'])
def get_todos():
    return jsonify(load_todos())

@app.route('/api/todos', methods=['POST'])
def add_todo():
    todo_data = request.json
    todos = load_todos()
    new_todo = {
        'id': str(uuid.uuid4()),
        'text': todo_data.get('text', ''),
        'completed': False
    }
    todos.append(new_todo)
    save_todos(todos)
    return jsonify(new_todo), 201

@app.route('/api/todos/<todo_id>', methods=['PUT'])
def update_todo(todo_id):
    todo_data = request.json
    todos = load_todos()
    for todo in todos:
        if todo['id'] == todo_id:
            if 'completed' in todo_data:
                todo['completed'] = todo_data['completed']
            if 'text' in todo_data:
                todo['text'] = todo_data['text']
            save_todos(todos)
            return jsonify(todo)
    return jsonify({'error': 'Todo not found'}), 404

@app.route('/api/todos/<todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    todos = load_todos()
    new_todos = [todo for todo in todos if todo['id'] != todo_id]
    if len(todos) == len(new_todos):
        return jsonify({'error': 'Todo not found'}), 404
    save_todos(new_todos)
    return '', 204

if __name__ == '__main__':
    app.run(debug=True, port=5000)
