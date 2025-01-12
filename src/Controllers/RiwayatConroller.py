from flask import Flask, request,render_template,session,redirect,url_for
from src.Models.Absen import Absen
from src.Models.Logbook import Logbook
from src.Models.Users import Users

class RiwayatController:
    @staticmethod
    def index():
        filter_user = request.args.getlist('user[]') 
        filter_tanggal_awal = request.args.get('tanggal_mulai')
        filter_tanggal_akhir = request.args.get('tanggal_akhir')

        absen = Absen()
        user = Users()
        data = absen.getAbsenWithUser(user=filter_user, tanggal_awal=filter_tanggal_awal, tanggal_akhir=filter_tanggal_akhir)
        data_user =  user.getUsers()
        return render_template('Views/riwayat/index.html', absen=data, user=data_user)

    @staticmethod
    def cetak_laporan():
        filter_user = request.args.getlist('user[]') 
        filter_tanggal_awal = request.args.get('tanggal_mulai')
        filter_tanggal_akhir = request.args.get('tanggal_akhir')

        absen = Absen()
        data = absen.getAbsenWithUser(user=filter_user, tanggal_awal=filter_tanggal_awal, tanggal_akhir=filter_tanggal_akhir)

        data_logbook = []
        for item in data:
            logbook = Logbook()
            data_item = {
                'id':item['id'],
                'user': item['users']['name'],
                'tanggal':item['tanggal'],
                'created_at':item['created_at'],
                'foto':item['foto'],
                'tanggal_keluar':item['tanggal_keluar'],
                'jam_keluar':item['jam_keluar'],
                'logbook': logbook.getLogbookByAbsenId(item['id'])
            }
            data_logbook.append(data_item)
        return render_template('Views/riwayat/cetak_laporan.html', absen=data_logbook)