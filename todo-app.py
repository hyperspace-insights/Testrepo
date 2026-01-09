from flask import Flask, request, jsonify

app = Flask(__name__)

class Todo:
    def __init__(self, id, title, completed=False):
        self.id = id
        self.title = title
        self.completed = completed

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed
        }

class TodoManager:
    def __init__(self):
        self.todos = {}
        self.next_id = 1

    def create_todo(self, title):
        todo = Todo(self.next_id, title)
        self.todos[self.next_id] = todo
        self.next_id += 1
        return todo

    def get_todos(self):
        return [todo.to_dict() for todo in self.todos.values()]

    def update_todo(self, id, title=None, completed=None):
        todo = self.todos.get(id)
        if not todo:
            return None
        if title is not None:
            todo.title = title
        if completed is not None:
            todo.completed = completed
        return todo

todo_manager = TodoManager()

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todo_manager.get_todos())

@app.route('/todos', methods=['POST'])
def create_todo():
    data = request.get_json()
    title = data.get('title')
    if not title:
        return jsonify({"error": "Title is required"}), 400
    todo = todo_manager.create_todo(title)
    return jsonify(todo.to_dict()), 201

@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    data = request.get_json()
    title = data.get('title')
    completed = data.get('completed')
    todo = todo_manager.update_todo(todo_id, title, completed)
    if not todo:
        return jsonify({"error": "Todo not found"}), 404
    return jsonify(todo.to_dict())

if __name__ == '__main__':
    app.run(debug=True)
