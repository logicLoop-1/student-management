import os
import sqlite3
from contextlib import closing
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
DB = os.environ.get("DB_PATH", "students.db")

PAGE = """
<h1>Student Management System</h1>
<form method="post">
  <input name="name" placeholder="Name" required>
  <input name="roll" placeholder="Roll number" required>
  <button>Add Student</button>
</form>
<h2>Students</h2>
<ul>
  {% for name, roll in students %}
    <li>{{ name }} ({{ roll }})</li>
  {% endfor %}
</ul>
"""

def query(sql, args=()):
    with closing(sqlite3.connect(DB)) as con, con:
        return con.execute(sql, args).fetchall()

query("CREATE TABLE IF NOT EXISTS students (name TEXT, roll TEXT)")

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        query("INSERT INTO students VALUES (?, ?)",
              (request.form["name"], request.form["roll"]))
        return redirect("/")
    return render_template_string(PAGE, students=query("SELECT name, roll FROM students"))

if __name__ == "__main__":
    app.run()