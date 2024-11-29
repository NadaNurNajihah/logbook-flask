from flask import render_template,request,redirect,session
from src.Models.Users import Users
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()
class AuthController:
    @staticmethod
    def login():
        return render_template('Views/auth/login.html')
    def login_post():
        email = request.form.get('email')
        password = request.form.get('password')
        users = Users()
        user = users.getUserByEmail(email)
        print(email)
        if len(user) == 0:
            return render_template('Views/auth/login.html')
        if bcrypt.check_password_hash(user[0]['password'], password):
            session['user'] = user[0]
            print(session['user'])
            return redirect('/')
        return render_template('Views/auth/login.html')