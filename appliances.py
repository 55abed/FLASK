# import flask
from flask import *
import pymysql
import os 
# initialise app 
app=Flask(__name__)

# configure upload folders
app.config["UPLOAD_FOLDER"]="static/images"


# define your route/endpoint
@app.route("/api/signup", methods=["POST"])
# define function to signup
def signup() :
    # get user inputs from the forms 
    username= request.form["username"]
    email=request.form["email"]
    password=request.form["password"]
    phone=request.form["phone"]
    # print the user info in terminal
    print("our username is", username)
    print("our email is", email)
    print("our password is", password)
    print("our phone is",phone)
    
    # establish connection to database
    connection=pymysql.connect(host="localhost",user="root",password="",        database="higgssokogarden")
    # define your cursor 
    cursor=connection.cursor()
    # define sql to insert
    sql="insert into users(username,email,password,phone) values(%s,%s,%s,%s)"
    # define your data 
    # NB: its the user inputs from step 3
    data=(username,email,password,phone)
    # execute/run query
    cursor.execute(sql,data)
    # commit/save changes
    connection.commit()
    # return rsponse to the user 
    return jsonify({"message":"signup succesful"})

# sign in /log in 
# define the route 
@app.route ("/api/signin" , methods=["POST"])
# define function 
def signin():
    # get user input from the form 
    email=request.form["email"]
    password=request.form["password"]
    # establish connection 
    connection=pymysql.connect(host="localhost",user="root",password="",database="higgssokogarden")
    # define your cursor 
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    # define sql to select
    sql="select * from users where email=%s and password=%s"
    # define your data 
    # NB: its the user inputs from step 3
    data=(email,password,)
    # execute/run query
    cursor.execute(sql,data)
    # check if user exists
    if cursor.rowcount==0:
        return jsonify({"message":"login failed"})
    else:
        user=cursor.fetchone()
        return jsonify({"message": "Log In Successful","user": user})
    
    # define your route
@app.route("/api/addproduct", methods=["POST"])
    # define function to signup
def addproducs():
    # get user inputs from the for  ms 
    product_name=request.form["product_name"]
    product_description=request.form["product_description"]
    product_cost=request.form["product_cost"]
    product_photo=request.files["product_photo"]

    # get filename
    filename=product_photo.filename

    # specify where image will be saved
    photopath=os.path.join(app.config["UPLOAD_FOLDER"],filename)

    # save the photo 
    product_photo.save(photopath)

    # establish connection to database
    connection=pymysql.connect(host="localhost",user="root",password="",        database="higgssokogarden")
    # define your cursor 
    cursor=connection.cursor()
    # define sql to insert
    sql="insert into product_details(product_name,product_description,product_cost,product_photo) values(%s,%s,%s,%s)"
    # define your data 
    data=(product_name,product_description,product_cost,filename)
    # execute/run query
    cursor.execute(sql,data)
    # commit/save changes
    connection.commit()
    # return rsponse to the user 
    return jsonify({"message":"product added succesful"})


# get/fetch products
# define your route/endpoint
@app.route("/api/getproducts")
# define your function 
def getproducts():
    #connection to database 
    connection=pymysql.connect(host="localhost",user="root",password="",        database="higgssokogarden")
    # define your cursor 
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    # define sql to select
    sql="select * from `product_details`"
    # execute/run query 
    cursor.execute(sql)
    # fetch all products
    allproducts=cursor.fetchall()

    return jsonify(allproducts)
# addaplliances
# define your route
@app.route("/api/addproduct", methods=["POST"])
    # define function to signup
def addproducts():
    # get user inputs 
    name=request.form["name"]
    brand=request.form["brand"]
    powerrating=request.form["powerrating"]
    category=request.form["category"]
    weight=request.form["weight"]
    price=request.form["price"]
    waranty=request.form["waranty"]
    photo=request.files["photo"]

     # get filename
    filename=photo.filename

    # specify where image will be saved
    photopath=os.path.join(app.config["UPLOAD_FOLDER"],filename)

    # save the photo 
    photo.save(photopath)

    # establish connection to database
    connection=pymysql.connect(host="localhost",user="root",password="",        database="higgssokogarden")
    # define your cursor 
    cursor=connection.cursor()
    # define sql to insert
    sql="insert into appliances(name,brand,powerating,category,weight,price,waranty,photo) values(%s,%s,%s,%s,%s,%s,%s,%s)"
    # define your data 
    data=(name,brand,powerrating,category,weight,price,waranty,filename)
    # execute/run query
    cursor.execute(sql,data)
    # commit/save changes
    connection.commit()
    # return rsponse to the user 
    return jsonify({"message":"product added succesful"})


# get/fetch products
# define your route/endpoint
@app.route("/api/getproduct")
# define your function 
def getproduct():
    #connection to database 
    connection=pymysql.connect(host="localhost",user="root",password="",        database="higgssokogarden")
    # define your cursor 
    cursor=connection.cursor(pymysql.cursors.DictCursor)
    # define sql to select
    sql="select * from appliances"
    # execute/run query 
    cursor.execute(sql)
    # fetch all products
    allproducts=cursor.fetchall()
    return jsonify(allproducts)











# run the app 
app.run(debug=True)