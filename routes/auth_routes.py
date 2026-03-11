from datetime import timedelta
from email.message import Message
import os
from dotenv import load_dotenv
from flask import Blueprint, app, current_app, flash, jsonify, make_response, redirect, render_template, Flask, request, session, url_for
from flask.views import MethodView
from flask_mail import Mail, Message
from werkzeug.security import generate_password_hash, check_password_hash

from utils.models import User, db
from utils.send_email import send_password

mail = Mail()

auth_routes = Blueprint('auth_routes', __name__)

################################## Login Route ##################################
class Login(MethodView):

    def get(self):
        saved_email = request.cookies.get('remember_email')
        saved_password = request.cookies.get('remember_password')
        return render_template("auth_ui/login.html", saved_email=saved_email, saved_password=saved_password)
    
    def post(self):
        if request.method == 'POST':
            try:
                email = request.form.get('email')
                password = request.form.get('password')
                remember = request.form.get('remember')

                if not email or not password:
                    flash("Please fill out all fields", "warning")
                    return redirect('/login')
                
                user = User.query.filter_by(email=email).first()
                if not user or not check_password_hash(user.password, password):
                    flash("Invalid email or password 1", "danger")
                    return redirect('/login')
                
                elif user and check_password_hash(user.password, password):
                    flash("Login successful", "success")
                    session['email'] = user.email
                    session['id'] = user.id
                    session['name'] = user.name

                    respond = make_response(redirect('/dashboard'))
                    if remember:
                        session.permanent = True    
                        app.permanent_session_lifetime =  timedelta(days=30)
                        respond.set_cookie('remember_email', user.email, max_age=30*24*60*60)
                        respond.set_cookie('remember_password', password, max_age=30*24*60*60)
                    else:
                        session.permanent = False
                        respond.set_cookie('remember_email', '', expires=0)
                        respond.set_cookie('remember_password', '', expires=0)
                    return respond
                else:
                    flash("Invalid email or password2", "danger")
                    return render_template("auth_ui/login.html")
                     
            except Exception as e:
                flash(f"An error occurred: {str(e)}", "danger")
                return render_template("auth_ui/login.html")
        

auth_routes.add_url_rule('/login', view_func=Login.as_view("login"), methods=['GET','POST'])

#################################### Registration Route ####################################
class Registration(MethodView):

    def get(self):
        return render_template("auth_ui/registration.html")
    
    
    def post(self):
        if request.method == 'POST':
            try:
                name = request.form.get('name')
                email = request.form.get('email')
                phone = request.form.get('phone')
                password = request.form.get('password')
                if User.query.filter_by(email=email).first():
                    flash("Email already registered", "danger")
                    return render_template("register.html")
                elif phone and User.query.filter_by(phone=phone).first():
                    flash("Phone number already registered", "danger")
                    return render_template("register.html")
                hashed_password = generate_password_hash(password) # Replace with actual hashing logic
                user = User(name=name, email=email, phone=phone, password=hashed_password)
                db.session.add(user)
                db.session.commit()

                flash("Registration successful! You can now log in.", "success")
            
                return redirect(url_for('login'))
            except Exception as e:
                db.session.rollback()
                flash(f"An error occurred: {str(e)}", "danger")
                return render_template("auth_ui/registration.html")
        
        else:
            return render_template("auth_ui/registration.html")
            
auth_routes.add_url_rule('/registration', view_func=Registration.as_view("register"), methods=['GET','POST'])


#################################### Forget Password Route ####################################
class ForgetPassword(MethodView):
    
    def get(self):
        saved_email = request.cookies.get('remember_email')
        return render_template("auth_ui/forgetpassword.html", saved_email=saved_email)
    
    
    def post(self):
        try:
            email = request.form.get('email')
            if not email:
                flash("Please enter your email", "warning")
                return redirect('/forgetpassword')
            
            user = User.query.filter_by(email=email).first()
            if not user:
                flash("Email not found", "danger")
                return redirect('/forgetpassword')
            else:
                send_password(email, user.password)
                flash("Password reset instructions have been sent to your email", "info")
                return redirect('/login')
            
        except Exception as e:
            flash(f"An error occurred: {str(e)}", "danger")
            return redirect('/forgetpassword')
auth_routes.add_url_rule('/forgetpassword', view_func=ForgetPassword.as_view("forgetpassword"), methods=['GET','POST'])


#################################### Logout Route ####################################
class Logout(MethodView):
    def get(self):
        session.clear()
        flash("You have been logged out", "info")
        return redirect('/login')
auth_routes.add_url_rule('/logout', view_func=Logout.as_view("logout"), methods=['GET'])