from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = "secretkey"

def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db()
        conn.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", 
                     (username, password, "user"))
        conn.commit()
        return redirect('/')
    return render_template('register.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    conn = get_db()
    user = conn.execute("SELECT * FROM users WHERE username=? AND password=?",
                        (username, password)).fetchone()
    if user:
        session['user'] = user['username']
        session['role'] = user['role']
        if user['role'] == 'admin':
            return redirect('/admin')
        return redirect('/dashboard')
    return "Invalid Login"

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/')
    return render_template('dashboard.html')

@app.route('/submit_complaint', methods=['GET', 'POST'])
def submit_complaint():
    if request.method == 'POST':
        complaint = request.form['complaint']
        user = session['user']
        conn = get_db()
        conn.execute("INSERT INTO complaints (username, text, status) VALUES (?, ?, ?)",
                     (user, complaint, "Pending"))
        conn.commit()
        return redirect('/dashboard')
    return render_template('submit_complaint.html')

@app.route('/admin')
def admin():
    if session.get('role') != 'admin':
        return redirect('/')
    conn = get_db()
    complaints = conn.execute("SELECT * FROM complaints").fetchall()
    return render_template('admin.html', complaints=complaints)

@app.route('/update_status/<int:id>')
def update_status(id):
    conn = get_db()
    conn.execute("UPDATE complaints SET status='Resolved' WHERE id=?", (id,))
    conn.commit()
    return redirect('/admin')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
