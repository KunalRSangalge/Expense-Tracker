import sqlite3
from flask import Flask, request, jsonify, render_template,redirect,url_for

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('expenses.db')
    conn.row_factory = sqlite3.Row  #can access data by column name instead of remembering indexes.
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    expenses = conn.execute('SELECT * FROM expenses').fetchall()
    conn.close()
    return render_template('index.html',expenses=expenses)



# The reason we separate them into / for displaying and /add for processing is a standard web development practice called separation of concerns
@app.route('/add',methods=['POST'])
def add_expense():
    date = request.form['date']
    category = request.form['category']
    amount = request.form['amount']
    desctription = request.form['description']

    conn = get_db_connection()
    conn.execute('INSERT INTO expenses (date,category,amount,description) VALUES (?,?,?,?)',
                 (date,category,amount,desctription))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/edit/<int:id>',methods=['POST'])


@app.route('/delete/<int:id>',methods=['POST'])
def delete_expense(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM expenses WHERE id = ?',(id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)