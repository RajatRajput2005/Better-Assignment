from flask import Flask, request, jsonify
from flask_cors import CORS
import uuid

app = Flask(__name__)
CORS(app)  # Allows frontend to talk to backend (important for React)

# Simulated in-memory database (you can replace with MongoDB, SQLite, etc.)
comments_db = []

# GET all comments
@app.route('/comments', methods=['GET'])
def get_comments():
    return jsonify(comments_db)

# POST a new comment
@app.route('/comments', methods=['POST'])
def add_comment():
    data = request.get_json()
    comment = {
        'id': str(uuid.uuid4()),
        'author': data.get('author'),
        'text': data.get('text')
    }
    comments_db.append(comment)
    return jsonify(comment), 201

# PUT (update) a comment
@app.route('/comments/<comment_id>', methods=['PUT'])
def update_comment(comment_id):
    data = request.get_json()
    for comment in comments_db:
        if comment['id'] == comment_id:
            comment['author'] = data.get('author', comment['author'])
            comment['text'] = data.get('text', comment['text'])
            return jsonify(comment)
    return jsonify({'error': 'Comment not found'}), 404

# DELETE a comment
@app.route('/comments/<comment_id>', methods=['DELETE'])
def delete_comment(comment_id):
    global comments_db
    comments_db = [c for c in comments_db if c['id'] != comment_id]
    return jsonify({'message': 'Deleted'}), 200

if __name__ == '__main__':
    app.run(debug=True)
