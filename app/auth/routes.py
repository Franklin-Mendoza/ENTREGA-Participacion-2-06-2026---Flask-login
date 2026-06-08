from flask import request, render_template, redirect, url_for, Blueprint, flash
from flask_login import login_user, logout_user, login_required
from app.app import db, bcrypt
from app.auth.models import Usuario

bp_auth = Blueprint('bp_auth', __name__, template_folder='templates')

@bp_auth.route("/registro", methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Verificar si el usuario ya existe
        usuario = Usuario.query.filter_by(username=username).first()
        if usuario:
            flash('El nombre de usuario ya existe.', 'danger')
            return redirect(url_for('bp_auth.registro'))

        # Cifrar la contraseña y guardar
        hash_password = bcrypt.generate_password_hash(password).decode('utf-8')
        nuevo_usuario = Usuario(username=username, password=hash_password)
        db.session.add(nuevo_usuario)
        db.session.commit()
        flash('Usuario registrado exitosamente.', 'success')
        return redirect(url_for('bp_auth.login'))

    return render_template('auth/registro.html')

@bp_auth.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        usuario = Usuario.query.filter_by(username=username).first()
        if usuario and bcrypt.check_password_hash(usuario.password, password):
            login_user(usuario)
            flash('Sesión iniciada correctamente.', 'success')
            return redirect(url_for('bp_core.index'))

        flash('Usuario o contraseña incorrectos.', 'danger')

    return render_template('auth/login.html')

@bp_auth.route("/logout")
@login_required
def logout():
    logout_user()
    flash('Sesión cerrada.', 'warning')
    return redirect(url_for('bp_auth.login'))
