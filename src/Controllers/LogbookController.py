from flask import Flask, request,render_template,session,redirect,url_for
from src.Models.Logbook import Logbook

class LogbookController:
    @staticmethod
    def index(absen_id):
        logbook = Logbook()
        data = logbook.getLogbookByAbsenId(absen_id)
        return render_template('Views/logbook/index.html',absen_id=absen_id, logbook=data)

    @staticmethod
    def create(absen_id):
        return render_template('Views/logbook/create.html', absen_id=absen_id)

    @staticmethod
    def store(absen_id):
        data = {
            'tanggal': request.form.get('tanggal'),
            'jam': request.form.get('jam'),
            'keterangan': request.form.get('keterangan'),
            'absen_id': absen_id,
            'user_id': session['user']['id']
        }
        logbook = Logbook()
        logbook.createLogbook(data)
        return redirect(url_for('logbook_index', absen_id=absen_id))

    @staticmethod
    def edit(absen_id, id):
        logbook = Logbook()
        data = logbook.getLogbookById(id)
        return render_template('Views/logbook/edit.html', absen_id=absen_id,id=id, logbook=data[0])

    @staticmethod
    def update(absen_id, id):
        data = {
            'tanggal': request.form.get('tanggal'),
            'jam': request.form.get('jam'),
            'keterangan': request.form.get('keterangan'),
        }
        logbook = Logbook()
        logbook.updateLogbook(id, data)
        
        return redirect(url_for('logbook_index', absen_id=absen_id))

    @staticmethod
    def delete(absen_id,id):
        logbook = Logbook()
        logbook.deleteLogbook(id)
        return redirect(url_for('logbook_index',absen_id=absen_id))

        