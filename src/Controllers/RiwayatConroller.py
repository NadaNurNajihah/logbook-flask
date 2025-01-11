from flask import Flask, request,render_template,session,redirect,url_for
from src.Models.Absen import Absen
from src.Models.Logbook import Logbook
from src.Models.Users import Users

class RiwayatController:
    @staticmethod
    def index():
        absen = Absen()
        user = Users()
        data = absen.getAbsenWithUser()
        data_user =  user.getUsers()
        return render_template('Views/riwayat/index.html', absen=data, user=data_user)