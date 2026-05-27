from flask import Flask, render_template, request
import pymysql

app = Flask(__name__)

# MySQL Connection
db = pymysql.connect(
    host='db',
    user='root',
    password='',   # add password if any
    database='flaskdb'
)

# Home Page
@app.route('/')
def home():

    cursor = db.cursor()

    # Fetch all rows
    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    cursor.close()

    return render_template('index.html', users=users)


# Save Form Data
@app.route('/submit', methods=['POST'])
def submit():

    username = request.form['username']
    email = request.form['email']

    cursor = db.cursor()

    sql = "INSERT INTO users(username, email) VALUES(%s, %s)"

    cursor.execute(sql, (username, email))

    db.commit()

    cursor.close()

    # Reload homepage
    return home()


if __name__ == '__main__':
    app.run(debug=True)