from flask import Flask, render_template, request, url_for, flash
from werkzeug.utils import redirect
from flask_mysqldb import MySQL

import os




app = Flask(__name__)
app.secret_key = 'many random bytes'

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'crud'

mysql = MySQL(app)

@app.route('/index')
def index():
    cur = mysql.connection.cursor()
    data = cur.fetchall()
    cur.close()

    return render_template('index.html', students=data)
@app.route('/Index')
def Index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM employees")
    data = cur.fetchall()
    cur.close()
    #e="E:\Python-Flask-MySQL-CRUD-App-main\static\pic\images.jpg"
    #pic1 = os.path.join(app.config['UPLOAD_FOLDER'], 'images.jpg')
#    return render_template('login.html')
@app.route('/EmployeeIndex')
def EmployeeIndex():
    #cur = mysql.connection.cursor()
    #cur.execute("SELECT * FROM students")
    #data = cur.fetchall()
    #cur.close()
    #e="E:\Python-Flask-MySQL-CRUD-App-main\static\pic\images.jpg"
    #pic1 = os.path.join(app.config['UPLOAD_FOLDER'], 'images.jpg')
    #return render_template('EmployeeIndex.html')
    return render_template('hello.html')
def ClientIndex():
    #cur = mysql.connection.cursor()
    #cur.execute("SELECT * FROM students")
    #data = cur.fetchall()
    #cur.close()
    #e="E:\Python-Flask-MySQL-CRUD-App-main\static\pic\images.jpg"
    #pic1 = os.path.join(app.config['UPLOAD_FOLDER'], 'images.jpg')
    return render_template('ClientIndex.html')



@app.route('/login', methods=['GET', 'POST'])
def login():
    # cur = mysql.connection.cursor()
    # cur.execute("SELECT * FROM students")
    # data = cur.fetchall()
    # cur.close()
    # msg=''
    # pic1 = "E:\Python-Flask-MySQL-CRUD-App-main\static\pic\images.jpg"
    pic1 = os.path.join(app.config['UPLOAD_FOLDER'], 'images.jpg')
    if request.method == 'POST':
        username = request.form['name']
        email = request.form['email']
        pic1 = os.path.join(app.config['UPLOAD_FOLDER'], 'images.jpg')

        # pic1="E:\Python-Flask-MySQL-CRUD-App-main\static\pic\images.jpg"
        print(username)
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM students WHERE name= username AND email= email ")

        pic1 = os.path.join(app.config['UPLOAD_FOLDER'], 'images.jpg')
        # record = cur.fetchone()
        # if record:
        #    session['login'] = True
        #    session['username'] = record[1]
        flash("Login Successfully")
        return render_template("EmployeeIndex.html", user_image=pic1)
        #return redirect(url_for('EmployeeIndex'))

@app.route('/insert', methods = ['POST'])
def insert():
    if request.method == "POST":
        flash("Data Inserted Successfully")
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO students (name, email, phone) VALUES (%s, %s, %s)", (name, email, phone))
        mysql.connection.commit()


@app.route('/delete/<string:id_data>', methods = ['GET'])
def delete(id_data):
    flash("Record Has Been Deleted Successfully")
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM students WHERE id=%s", (id_data,))
    mysql.connection.commit()
    #return redirect(url_for('Index'))



@app.route('/update', methods= ['POST', 'GET'])
def update():
    if request.method == 'POST':
        id_data = request.form['id']
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']

        cur = mysql.connection.cursor()
        cur.execute("""
        UPDATE students SET name=%s, email=%s, phone=%s
        WHERE id=%s
        """, (name, email, phone, id_data))
        flash("Data Updated Successfully")
        #return redirect(url_for('Index'))




if __name__ == "__main__":
    app.run(debug=True)
