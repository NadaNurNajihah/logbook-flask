from flask import render_template,redirect,request
from src.Models.Users import Users
from flask_bcrypt import Bcrypt
bcrypt = Bcrypt()

class UsersController:
    @staticmethod 
    def index():
        users = Users()
        return render_template('Views/users/index.html',users=users.getUsers())
    @staticmethod
    def create():
        return render_template('Views/users/create.html')
    @staticmethod
    def store():
        data = {
            'name':request.form.get('name'),
            'email':request.form.get('email'),
            'password':bcrypt.generate_password_hash('password').decode('utf-8'),
            'no_hp':request.form.get('no_hp'),
            'is_admin' : 1 if request.form.get('is_admin') == 'on' else 0

        }
        users = Users()
        users.createUser(data)
        return redirect('/user')
    @staticmethod
    def edit(id):
        users = Users()
        data = users.getUserById(id)
        print(data)
        return render_template('Views/users/edit.html',user=data)
    @staticmethod
    def update(id):
        data = {
            'name':request.form.get('name'),
            'email':request.form.get('email'),
            'no_hp':request.form.get('no_hp'),

        }
        users = Users()
        users.updateUser(id,data)
        return redirect('/user')
    @staticmethod
    def delete(id):
        users = Users()
        users.deleteUser(id)
        return redirect('/user')

        