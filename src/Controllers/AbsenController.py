from flask import Flask, request,render_template,session,redirect,url_for

class AbsenController:
    @staticmethod
    def index():
        return render_template('Views/absen/index.html')