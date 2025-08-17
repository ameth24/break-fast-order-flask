from flask import Flask, render_template, request, redirect, jsonify
import psycopg2

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        dbname="breakfast_app",
        user="gaye",
        password="Postgres.2424",
        host="localhost",
        port="5433"  # Replace with your PostgreSQL port if different
    )
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    choices = request.form.getlist('choices')
    choices_str = '{' + ','.join(choices) + '}'  # Format choices as a PostgreSQL array
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO users (name, choices) VALUES (%s, %s)", (name, choices_str))
    conn.commit()
    cur.close()
    conn.close()

    return redirect('/results')

@app.route('/results')
def results():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT name, choices FROM users")
    results = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('results.html', results=results)

@app.route('/api/users', methods=['GET'])
def get_users():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT name, choices FROM users")
    users = cur.fetchall()
    cur.close()
    conn.close()

    # Format the results into a list of dictionaries
    users_list = [{'name': user[0], 'choices': user[1]} for user in users]
    return jsonify(users_list)

if __name__ == '__main__':
    app.run(debug=True)
