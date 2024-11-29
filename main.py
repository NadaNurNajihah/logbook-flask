import os

from flask import Flask, request,render_template,session,redirect,url_for
from src.Controllers.AuthController import AuthController
from src.Controllers.UsersController import UsersController
from src.Controllers.AbsenController import AbsenController
from src.utils.helper import get_len_user
from functools import wraps

app = Flask(__name__,template_folder='src')
app.secret_key = 'N3pIa1mnfmI@H!s'

@app.context_processor
def inject_users():
    len_user = get_len_user()
    return dict(len_user = len_user)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function
def already_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' in session:
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

@app.route("/")
@login_required
def index():
    return AbsenController.index()

@app.route("/login", methods=['GET', 'POST'])
@already_logged_in
def login():
    if request.method == 'POST':
        return AuthController.login_post()
    return AuthController.login()

@app.route("/user", methods=['GET'])
@login_required
def user_index():
    return UsersController.index()

@app.route("/user/create", methods=['GET'])
@login_required
def user_create():
    return UsersController.create()

@app.route("/user/store", methods=['POST'])
@login_required
def user_store():
    return UsersController.store()

@app.route("/user/<id>/edit", methods=['GET'])
@login_required
def user_edit(id):
    return UsersController.edit(id)

@app.route("/user/<id>/update", methods=['POST'])
@login_required
def user_update(id):
    return UsersController.update(id)

@app.route("/user/<id>/delete", methods=['POST'])
@login_required
def user_delete(id):
    return UsersController.delete(id)
    


def main():
    app.run(port=int(os.environ.get('PORT', 5000)),debug=True)

if __name__ == "__main__":
    main()
