# File: app.py
from flask import Flask, render_template, request, redirect, url_for, jsonify
from datetime import datetime
import models
from database import engine
from sqlalchemy.orm import Session

app = Flask(__name__)

# Create database tables
models.Base.metadata.create_all(bind=engine)

@app.route('/')
def index():
    with Session(engine) as session:
        # Get all tasks, ordered by creation date (newest first)
        tasks = session.query(models.Task).order_by(models.Task.created_at.desc()).all()
        return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    title = request.form.get('title')
    if title:
        with Session(engine) as session:
            new_task = models.Task(title=title)
            session.add(new_task)
            session.commit()
    return redirect(url_for('index'))

@app.route('/complete/<int:task_id>')
def complete_task(task_id):
    with Session(engine) as session:
        task = session.get(models.Task, task_id)
        if task:
            task.completed = True
            task.completed_at = datetime.now()
            session.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    with Session(engine) as session:
        task = session.get(models.Task, task_id)
        if task:
            session.delete(task)
            session.commit()
    return redirect(url_for('index'))

@app.route('/api/tasks', methods=['GET'])
def api_tasks():
    with Session(engine) as session:
        tasks = session.query(models.Task).order_by(models.Task.created_at.desc()).all()
        return jsonify([{
            'id': task.id,
            'title': task.title,
            'completed': task.completed,
            'created_at': task.created_at.isoformat(),
            'completed_at': task.completed_at.isoformat() if task.completed_at else None
        } for task in tasks])

if __name__ == '__main__':
    app.run(debug=True)