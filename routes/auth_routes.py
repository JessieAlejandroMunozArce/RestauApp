from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models.user import User
from models import db

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user)
            flash("Bienvenido, " + username, "success")
            return redirect(url_for('dashboard.index'))
        else:
            flash("Usuario o contraseña incorrectos", "danger")

    return render_template('login.html')


@auth_bp.route('/register', methods=['GET', 'POST'])
@login_required
def register():
    # Solo admin puede registrar
    if current_user.role != "admin":
        flash("No tienes permisos para registrar usuarios.")
        return redirect(url_for('dashboard.index'))

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # verificar si existe
        existing = User.query.filter_by(username=username).first()
        if existing:
            flash("El usuario ya existe.")
            return redirect(url_for('auth.register'))

        # crear usuario staff
        new_user = User(username=username, role="staff")
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()

        flash("Usuario creado correctamente.")
        return redirect(url_for('auth.list_users'))

    return render_template('auth/register.html')


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada", "info")
    return redirect(url_for('auth.login'))


@auth_bp.route('/users')
@login_required
def list_users():
    if current_user.role != "admin":
        flash("No tienes permiso.")
        return redirect(url_for('dashboard.index'))

    users = User.query.all()
    return render_template('auth/users.html', users=users)


@auth_bp.route('/users/edit/<int:user_id>', methods=['GET', 'POST'])
@login_required
def edit_user(user_id):
    if current_user.role != "admin":
        flash("No tienes permiso.")
        return redirect(url_for('dashboard.index'))

    user = User.query.get_or_404(user_id)

    if request.method == 'POST':
        username = request.form['username']
        role = request.form['role']

        # Evitar duplicados (usuario diferente con el mismo nombre)
        existing = User.query.filter(User.username == username, User.id != user_id).first()
        if existing:
            flash("Ese nombre de usuario ya existe.", "warning")
            return redirect(url_for('auth.edit_user', user_id=user_id))

        user.username = username
        user.role = role

        db.session.commit()
        flash("Usuario actualizado correctamente.", "success")
        return redirect(url_for('auth.list_users'))

    return render_template('auth/edit_user.html', user=user)



@auth_bp.route('/users/delete/<int:user_id>', methods=['POST'])
@login_required
def delete_user(user_id):
    if current_user.role != "admin":
        flash("No tienes permiso.")
        return redirect(url_for('dashboard.index'))

    user = User.query.get_or_404(user_id)

    if user.username == "admin":
        flash("No puedes eliminar al usuario principal.", "danger")
        return redirect(url_for('auth.list_users'))

    db.session.delete(user)
    db.session.commit()

    flash("Usuario eliminado.", "info")
    return redirect(url_for('auth.list_users'))



