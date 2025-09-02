from db import add_student
import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        name = request.form.get("name")
        matric = request.form.get("matric")
        add_student(name, matric)
        return "Submitted successfully"

    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/student/<int:id>')
def students(id):
    conn = sqlite3.connect('app.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("""SELECT name, matric FROM student WHERE id = ?""", (id,))
    student = cursor.fetchone()
    conn.close()
    return render_template('student.html', name = student["name"], matric = student["matric"])



if __name__ == '__main__':
    app.run(debug=True)

