from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuración RDS (Asegúrate de que estos datos sean correctos)
USER = 'admin'
PASSWORD = 'AdminLab2026!'
ENDPOINT = 'db-lab-reserve.ccyl4kmtby4h.us-east-1.rds.amazonaws.com'
DB_NAME = 'lab_db'

app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://{USER}:{PASSWORD}@{ENDPOINT}/{DB_NAME}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Modelo con nuevos campos
class Reserva(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    estudiante = db.Column(db.String(100), nullable=False)
    equipo = db.Column(db.String(100), nullable=False)
    fecha_entrega = db.Column(db.String(20), nullable=False)
    fecha_devolucion = db.Column(db.String(20), nullable=False)
    descripcion = db.Column(db.Text, nullable=True)

@app.route('/')
def index():
    reservas = Reserva.query.all()
    return render_template('index.html', reservas=reservas)

@app.route('/reservar', methods=['POST'])
def reservar():
    nueva = Reserva(
        estudiante=request.form['estudiante'],
        equipo=request.form['equipo'],
        fecha_entrega=request.form['fecha_entrega'],
        fecha_devolucion=request.form['fecha_devolucion'],
        descripcion=request.form['descripcion']
    )
    db.session.add(nueva)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/cancelar/<int:id>')
def cancelar(id):
    res = Reserva.query.get(id)
    db.session.delete(res)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
