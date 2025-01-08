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
            if password == "password":
                return redirect("/reset-password")
            return redirect('/')
        return render_template('Views/auth/login.html')

    @staticmethod
    def logout():
        session.pop('user', None)
        return redirect('/login')
    
    @staticmethod
    def reset_password():
        return render_template('Views/auth/reset-password.html')

    @staticmethod
    def reset_password_post():
        data = {
            'password': bcrypt.generate_password_hash(request.form.get('password')).decode('utf-8')
        }
        id = session['user']['id']
        users = Users()
        users.updateUser(id,data)
        session.pop('user', None)
        return redirect('/login')