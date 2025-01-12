import os

from flask import Flask, request,render_template,session,redirect,url_for
from src.Controllers.AuthController import AuthController
from src.Controllers.UsersController import UsersController
from src.Controllers.AbsenController import AbsenController
from src.Controllers.LogbookController import LogbookController
from src.Controllers.RiwayatConroller import RiwayatController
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

@app.route("/absen/store", methods=['POST'])
@login_required
def absen_store():
    return AbsenController.store()

@app.route("/absen/<id>", methods=['GET'])
@login_required
def absen_show(id):
    return AbsenController.show(id)

@app.route("/absen/<id>/absen-keluar", methods=['POST'])
@login_required
def absen_keluar(id):
    return AbsenController.absen_keluar(id)

@app.route("/absen/cetak-laporan", methods=['GET'])
@login_required
def absen_cetak_laporan():
    return AbsenController.cetak_laporan()    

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

@app.route("/user/<id>", methods=['GET'])
@login_required
def user_show(id):
    return UsersController.show(id)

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
    

@app.route("/absen/<absen_id>/logbook", methods=['GET'])
@login_required
def logbook_index(absen_id):
    return LogbookController.index(absen_id)

@app.route("/absen/<absen_id>/logbook/create", methods=['GET'])
@login_required
def logbook_create(absen_id):
    return LogbookController.create(absen_id)

@app.route("/absen/<absen_id>/logbook/store", methods=['POST'])
@login_required
def logbook_store(absen_id):
    return LogbookController.store(absen_id)

@app.route("/absen/<absen_id>/logbook/<id>/edit", methods=['GET'])
@login_required
def logbook_edit(absen_id,id):
    return LogbookController.edit(absen_id,id)

@app.route("/absen/<absen_id>/logbook/<id>/update", methods=['POST'])
@login_required
def logbook_update(absen_id,id):
    return LogbookController.update(absen_id,id)

@app.route("/absen/<absen_id>/logbook/<id>/delete", methods=['POST'])
@login_required
def logbook_delete(absen_id,id):
    return LogbookController.delete(absen_id,id)

@app.route("/riwayat", methods=['GET'])
@login_required
def riwayat_index():
    return RiwayatController.index()

@app.route("/riwayat/cetak-laporan", methods=['GET'])
@login_required
def riwayat_cetak_laporan():
    return RiwayatController.cetak_laporan()

@app.route("/logout" , methods=['POST'])
@login_required
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route("/reset-password", methods=["GET","POST"])
@login_required
def reset_password():
    if request.method == 'POST':
        return AuthController.reset_password_post()
    return AuthController.reset_password()


def main():
    app.run(port=int(os.environ.get('PORT', 5000)),debug=True)

if __name__ == "__main__":
    main()

