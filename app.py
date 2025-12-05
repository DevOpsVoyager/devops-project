from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('todos.db')
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS todos (id INTEGER PRIMARY KEY, task TEXT)')
    conn.commit()
    conn.close()

init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    conn = sqlite3.connect('todos.db')
    c = conn.cursor()
    if request.method == 'POST':
        task = request.form['task']
        c.execute('INSERT INTO todos (task) VALUES (?)', (task,))
        conn.commit()
    c.execute('SELECT * FROM todos')
    todos = c.fetchall()
    conn.close()
    html = '''
    <form method="post">
        <input type="text" name="task">
        <input type="submit">
    </form>
    <ul>{% for todo in todos %}<li>{{ todo[1] }}</li>{% endfor %}</ul>
    '''
    return render_template_string(html, todos=todos)

if __name__ == '__main__':
    # Only for local development
    app.run(host='0.0.0.0', port=5000, debug=True)