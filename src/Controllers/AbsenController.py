from flask import Flask, request,render_template,session,redirect,url_for
from datetime import datetime
from src.Models.Absen import Absen
from src.Models.Logbook import Logbook
import humanize

class AbsenController:
    @staticmethod
    def index():
        absen = Absen()
        data = absen.getAbsenByUserId(session['user']['id'])
        is_last_masuk = 1
        if len(data) > 0:
            if data[0]['has_absen_keluar'] == 1:
                is_last_masuk = 0
        return render_template('Views/absen/index.html',absen=data, is_last_masuk=is_last_masuk)
        
    @staticmethod
    def store():
        data = {
            'foto':request.form.get('image-base-64'),
            'user_id':session['user']['id'],
            'tanggal': datetime.now().strftime('%Y-%m-%d')
        }

        absen = Absen()
        absen.createAbsen(data)
        return redirect(url_for('index'))

    @staticmethod
    def show(id):
        absen = Absen()
        data = absen.getAbsenById(id)
        return render_template('Views/absen/show.html',absen=data[0])

    @staticmethod
    def absen_keluar(id):
        absen = Absen()
        data = {
            'has_absen_keluar': 1,
            'tanggal_keluar': datetime.now().strftime('%Y-%m-%d'),
            'jam_keluar': datetime.now().strftime('%H:%M:%S')
        }
        absen.updateAbsen(id,data)
        return redirect(url_for('index'))
    
    @staticmethod
    def cetak_laporan():
        absen = Absen()
        data = absen.getAbsenByUserId(session['user']['id'])

        data_logbook = []
        for item in data:
            logbook = Logbook()
            data_item = {
                'id':item['id'],
                'tanggal':item['tanggal'],
                'created_at':item['created_at'],
                'foto':item['foto'],
                'tanggal_keluar':item['tanggal_keluar'],
                'jam_keluar':item['jam_keluar'],
                'logbook': logbook.getLogbookByAbsenId(item['id'])
            }
            data_logbook.append(data_item)
        return render_template('Views/absen/cetak_laporan.html',absen=data_logbook)

    
        