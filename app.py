from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)


@app.route('/')
def home():

    db = pymysql.connect(
        host='db',
        user='root',
        password='root',
        database='flaskdb'
    )

    cursor = db.cursor()

    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template('index.html', users=users)


@app.route('/submit', methods=['POST'])
def submit():

    username = request.form['username']
    email = request.form['email']

    db = pymysql.connect(
        host='db',
        user='root',
        password='root',
        database='flaskdb'
    )

    cursor = db.cursor()

    sql = "INSERT INTO users(username, email) VALUES(%s, %s)"

    cursor.execute(sql, (username, email))

    db.commit()

    cursor.close()
    db.close()

    return redirect('/')


if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)