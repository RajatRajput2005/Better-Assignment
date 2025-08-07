import React, { useEffect, useState } from "react";
import "./App.css";

const API_URL = "http://localhost:5000/comments";

export default function CommentSection() {
  const [comments, setComments] = useState([]);
  const [author, setAuthor] = useState("");
  const [text, setText] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Load comments from backend
  useEffect(() => {
    fetch(API_URL)
      .then((res) => {
        if (!res.ok) throw new Error("Failed to load comments");
        return res.json();
      })
      .then((data) => {
        setComments(data);
        setLoading(false);
      })
      .catch((err) => {
        console.error("Error fetching comments:", err); // <-- log error
        setError("Could not connect to backend. Is it running?");
        setLoading(false);
      });
  }, []);

  // Add a new comment
  const addComment = () => {
    setError(null);
    fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ author, text }),
    })
      .then((res) => {
        if (!res.ok) throw new Error("Failed to add comment");
        return res.json();
      })
      .then((data) => {
        setComments([...comments, data]);
        setAuthor("");
        setText("");
      })
      .catch((err) => setError(err.message));
  };

  // Delete a comment
  const deleteComment = (id) => {
    fetch(`${API_URL}/${id}`, {
      method: "DELETE",
    }).then(() => {
      setComments(comments.filter((comment) => comment.id !== id));
    });
  };

  return (
    <div className="comment-section">
      <h2>Comments</h2>
      <div className="comment-form">
        <input
          className="input-author"
          value={author}
          onChange={(e) => setAuthor(e.target.value)}
          placeholder="Your name"
        />
        <input
          className="input-text"
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Write a comment"
        />
        <button
          className="add-btn"
          onClick={addComment}
          disabled={!author.trim() || !text.trim()}
        >
          Add
        </button>
      </div>
      {error && <div style={{ color: "red", marginBottom: "1rem" }}>{error}</div>}
      {loading ? (
        <div>Loading...</div>
      ) : comments.length === 0 ? (
        <div className="no-comments">No comments yet.</div>
      ) : (
        <ul className="comment-list">
          {comments.map((comment) => (
            <li key={comment.id} className="comment-item">
              <div className="comment-content">
                <span className="comment-author">
                  {comment.author || "Anonymous"}:
                </span>
                <span className="comment-text">{comment.text}</span>
              </div>
              <button
                className="delete-btn"
                onClick={() => deleteComment(comment.id)}
                title="Delete"
              >
                ❌
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}