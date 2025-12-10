from flask import Flask, redirect, render_template, request, session
from flask_session import Session
from datetime import timedelta
import mysql.connector
from contextlib import contextmanager



app = Flask(__name__)

app.config.update(
    SESSION_TYPE="filesystem",
    SESSION_FILE_DIR="/flask_session_data",
    SESSION_PERMANENT=True,
    PERMANENT_SESSION_LIFETIME=timedelta(minutes=10),
    SESSION_REFRESH_EACH_REQUEST=True,
    SESSION_COOKIE_SECURE=True
)

Session(app)

@contextmanager
def db_curr():
    mydb=None
    cursor= None
    try:
        mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="rootroot",
            database="flytau_db",
            autocommit=True
        )
        cursor=mydb.cursor()
        yield cursor
    except mysql.connector.Error as err:
        raise err
    finally:
        if cursor:
            cursor.close()
        if mydb:
            mydb.close()

            # with db_curr() as cursor:
            # cursor.execute("USE flytau_db")
            # cursor.execute("SELECT * FROM flytau_db.airplane")
            # all_data = cursor.fetchall()


@app.errorhandler(404)
def error(e):
    return redirect('/')

@app.route('/', methods = ['POST','GET'])
def home_page():
    if request.method == 'POST':
        first_name=request.form.get("first_name")
        last_name = request.form.get("last_name")
        password = request.form.get("pass")
        return render_template('home_page.html', first_name=first_name, last_name=last_name,password=password)
    else:
        return render_template('home_page.html')


@app.route('/signup')
def signup():
    return render_template('sign_up_form.html')

@app.route('/login')
def login():
    return render_template('login_form.html')

@app.route('/manager')
def manager():
    return render_template('managers.html')

if __name__ == "__main__":
    app.run(debug=True)