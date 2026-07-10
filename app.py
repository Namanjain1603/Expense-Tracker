import mysql.connector
from flask import Flask, request, render_template, flash,url_for,redirect,session
from functools import wraps

app = Flask(__name__)

app.secret_key = "secret123"

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Naman@1603",
    database="expense_tracker"
)

cursor = conn.cursor()

# start
@app.route('/')
def start():
    return render_template('index.html')

# Register Page
@app.route('/register_page')
def register_page():
    return render_template('register.html')

# Register Form
@app.route('/register_form',methods=['post'])
def register_form():
    name = request.form['name']
    email = request.form['email']
    password = request.form['password']
    cursor.execute("""select * from user_detail where email=%s""",(email,))
    result = cursor.fetchone()
    if result:
        flash("Email already registered!!! Redirecting to login page...")
        return redirect(url_for('login_page'))
    cursor.execute("""insert into user_detail(name,email,password) values(%s,%s,%s)""",(name,email,password))
    uid = cursor.lastrowid
    cursor.execute("""insert into total_expense values(%s,0)""",(uid,))
    conn.commit()
    flash("Registered Successfully!!! Redirecting to login page...")
    return redirect(url_for('login_page'))

# Login Page
@app.route('/login_page')
def login_page():
    return render_template('index.html')

# Login Form
@app.route('/login_form',methods=['post'])
def login_form():
    email= request.form['email']
    password = request.form['password']
    cursor.execute("""select * from user_detail where email=%s and password=%s""",(email,password))
    result = cursor.fetchone()
    if result:
        session['email']=email
        cursor.execute("""select uid,name from user_detail where email=%s""",(email,))
        result=cursor.fetchone()
        session['uid']=result[0]
        session['name']=result[1]
        cursor.execute("""select total from total_expense where uid=%s""",(session['uid'],))
        result=cursor.fetchone()
        session['total']=result[0]
        return redirect(url_for('dashboard'))
    flash("Invalid E-Mail or Password")
    return redirect(url_for('login_page'))

# Login Check Function
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'email' not in session:
            return redirect(url_for('login_page'))
        return f(*args, **kwargs)
    return decorated_function

# dashboard page
@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html',name = session['name'],total=session['total'])

# Add transaction page
@app.route('/add_transaction_page')
@login_required
def add_transaction_page():
    return render_template('add_transaction.html')

# Add transaction Form
@app.route('/add_transaction_form',methods=['post'])
@login_required
def add_transaction_form():
    amount = request.form['amount']
    category = request.form['category']
    uid = session['uid']
    cursor.execute("""insert into history(uid,amount,category) values(%s,%s,%s)""",(uid,amount,category))
    cursor.execute("""update total_expense set total = total + %s where uid = %s""",(amount,uid))
    conn.commit()
    cursor.execute("""select total from total_expense where uid=%s""",(uid,))
    result=cursor.fetchone()
    session['total']=result[0]
    flash("Transaction successfully added!!!")
    return redirect(url_for('add_transaction_page')) 

# History
@app.route('/history')
@login_required
def history():
    uid = session['uid']
    cursor.execute(""" select amount,category,date from history where uid=%s order by hid desc""", (uid,))
    transactions = cursor.fetchall()
    return render_template("history.html",transactions=transactions)

# logout
@app.route('/logout')
@login_required
def logout():
    session.clear()
    return redirect(url_for('login_page'))

if __name__ == "__main__":
    app.run(debug=True)