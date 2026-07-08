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
def login_page():
    return render_template('dashboard.html')

# login form
@app.route('/login',methods=['post'])
def login():
    conn.reconnect()
    username = request.form['username']
    password = request.form['password']
    cursor.execute("""select * from shops where username=%s and password=%s""",(username,password)) #change
    result = cursor.fetchone()
    if result:
        session['username']=username
        return redirect(url_for('home'))
    flash("Invalid Username or Password")
    return redirect(url_for('login_page'))

# # login check function
# def login_required(f):
#     @wraps(f)
#     def decorated_function(*args, **kwargs):
#         if 'username' not in session:
#             return redirect(url_for('login_page'))
#         return f(*args, **kwargs)
#     return decorated_function

# # home page
# @app.route('/home')
# @login_required
# def home():
#     username = session.get('username')
#     cursor.execute("""select shop_name,shop_id from shops where username=%s""",(username,))
#     result=cursor.fetchone()
#     session['shopname']=result[0]
#     session['shop_id']=result[1]
#     return render_template('Home.html',name=session['shopname'])

# # Purchase Page
# @app.route('/purchasepage')
# @login_required
# def purchasepage():
#     shop_id = session['shop_id']
#     cursor.execute("""select category_name from categories where shop_id = %s""",(shop_id,))
#     categories=[row[0] for row in cursor.fetchall()]
#     return render_template('Purchase.html',name=session['shopname'],categories=categories)

# # Purchase Entry
# @app.route('/purchaseentry',methods=["post"])
# @login_required
# def purchaseentry():
#     shop_id = session['shop_id']
#     category_name = request.form['category']
#     item_id = request.form['item_id']
#     qty = int(request.form['qty'])
#     if qty <= 0:
#         return "Invalid Quantity"
#     if category_name == "new":
#         category_name = request.form['new_category']
#         cursor.execute(""" insert into categories(shop_id,category_name) values (%s,%s)""",(shop_id,category_name))
#         cursor.execute(""" select category_id from categories where shop_id = %s and category_name = %s """,(shop_id,category_name))
#         category_id = cursor.fetchone()[0]
#         cursor.execute(""" insert into items values (%s,%s,%s)""",(shop_id,category_id,item_id))
#         cursor.execute( """ insert into inventory (shop_id, category_id, item_id, qty) VALUES(%s,%s,%s,%s) """, (shop_id, category_id, item_id, qty))
#     else:
#         cursor.execute(""" select category_id from categories where shop_id = %s and category_name = %s """,(shop_id,category_name))
#         category_id = cursor.fetchone()[0]
#         cursor.execute(""" select qty from inventory where shop_id = %s and category_id = %s and item_id = %s""",(shop_id,category_id,item_id))
#         result = cursor.fetchone()
#         if result:
#             cursor.execute(""" update inventory set qty = qty + %s where shop_id = %s and category_id = %s and item_id = %s """,(qty, shop_id, category_id, item_id))
#         else:
#             cursor.execute(""" insert into items values (%s,%s,%s)""",(shop_id,category_id,item_id))
#             cursor.execute( """ insert into inventory (shop_id, category_id, item_id, qty) VALUES(%s,%s,%s,%s) """, (shop_id, category_id, item_id, qty))
#     cursor.execute(""" insert into purchase(shop_id,category_id,item_id,qty) values (%s,%s,%s,%s)""",(shop_id,category_id,item_id,qty))
#     conn.commit()
#     flash("Purchase Entry Successful")
#     return redirect(url_for('purchasepage'))

# # Sell Page
# @app.route('/sellpage')
# @login_required
# def sellpage():
#     shop_id = session['shop_id']
#     cursor.execute("""select category_name from categories where shop_id = %s""",(shop_id,))
#     categories=[row[0] for row in cursor.fetchall()]
#     return render_template('Sell.html',name=session['shopname'],categories=categories)

# # Sell Entry
# @app.route('/sellentry',methods=['post'])
# @login_required
# def sellentry():
#     shop_id = session['shop_id']
#     category_name = request.form['category_name']
#     item_id = request.form['item_id']
#     qty = int(request.form['qty'])
#     if qty <= 0:
#         flash("Invalid Quantity")
#         return redirect(url_for('sellpage'))
#     cursor.execute(""" select category_id from categories where shop_id = %s and category_name = %s """,(shop_id,category_name))
#     category_id = cursor.fetchone()[0]
#     cursor.execute("""select qty from inventory where shop_id=%s and category_id=%s and item_id=%s""",(shop_id, category_id, item_id))
#     result = cursor.fetchone()
#     if result is None:
#         flash(f"{item_id} {category_name} not found.\\nCheck Item ID.")
#         return redirect(url_for('sellpage'))
#     available_qty=result[0]
#     if qty <= available_qty:
#         cursor.execute(""" update inventory set qty = qty - %s where shop_id=%s and category_id=%s AND item_id=%s """,(qty, shop_id, category_id, item_id))
#         cursor.execute(""" insert into sales(shop_id,category_id,item_id,qty) values (%s,%s,%s,%s)""",(shop_id,category_id,item_id,qty))
#         conn.commit()
#         flash(f"Sold {qty} qty of {item_id} {category_name}")
#         return redirect(url_for('sellpage'))
#     else:
#         flash(f"{qty} qty of {item_id} {category_name} is not available.\\nAvailable Stock: {available_qty}")
#         return redirect(url_for('sellpage'))

# # logout button
# @app.route('/logout',methods=["post"])
# def logout():
#     session.clear()
#     return redirect(url_for('login_page'))

if __name__ == "__main__":
    app.run(debug=True)