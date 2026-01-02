from flask import Flask, render_template, request, redirect, url_for, flash, make_response, session
from werkzeug.utils import secure_filename
import os

app =Flask(__name__)
app.secret_key = "secret123"

app.config['UPLOAD_FOLDER'] = 'uploads'

if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])
#home page route
@app.route('/')
def home():
    return render_template('home.html')
#variable rote
@app.route('/hello/<name>')
def hello(name):
    return f"Hello{name}, welcome to flask!"
#login route
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method == 'POST':
        #RETRIVE USERNAME FROM FORM INPUT
        username = request.form['username']
        session['user'] = username
        flash("login successful!")
        return redirect(url_for('dashboard'))
    return render_template('login.html')

#DASHBOARD ROUTE
@app.route('/dashboard')
def dashboard():
    #retrieve username from session
    user = session.get('user')
    #pass username to dashboard template
    return render_template('dashboard.html',user=user)

#LOGOUT ROUTE
@app.route('/logout')
def logout():
    #Remove user data from session
    session.pop('user',None)
    #Show logout message
    flash("Logged out successfully")
    #Redirect to home page
    return redirect(url_for('home'))

#SET COOKIE ROUTE
@app.route('/set-cookie')
def set_cookie():
    response = make_response("cookie has been set")
    response.set_cookie('course', 'Flask') 

    return response

#GET COOKIE ROUTE
@app.route('/get-cookie')
def get_cookie():
    course = request.cookies.get('course')
    return f"Cookie value is: {course}"

#FILE UPLOAD ROUTE
@app.route("/upload", methods=["GET","POST"])
def upload():
    if request.method =="POST":
        file = request.files.get("file")
        if not file or file.filename == "":
            flash("No file selected","error")
            return redirect(url_for("upload"))

        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
        flash("File upload successfully!","success")
        return redirect(url_for("upload"))
    return render_template("upload.html")

# ERROR HANDLING
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'),404

# RUN SERVER
if __name__ == '__main__':
    app.run(debug=True)