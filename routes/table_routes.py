# routes/table_routes.py
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models.table import Table
from models import db

# Nombre del Blueprint
table_bp = Blueprint('table', __name__, url_prefix='/tables')


# =============================
#   LISTAR MESAS
# =============================
@table_bp.route('/')
@login_required
def list_tables():
    tables = Table.query.order_by(Table.number).all()
    return render_template('tables/list.html', tables=tables)


# =============================
#   CREAR MESA
# =============================
@table_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_table():
    if current_user.role != "admin":
        flash("No tienes permiso para crear mesas.", "danger")
        return redirect(url_for('table.list_tables'))

    if request.method == 'POST':
        number = request.form.get('number')
        status = request.form.get('status')

        if not number.isdigit():
            flash("El número debe ser un valor numérico.", "danger")
            return redirect(url_for('table.create_table'))

        # Validar duplicados
        if Table.query.filter_by(number=number).first():
            flash("Ese número de mesa ya existe.", "danger")
            return redirect(url_for('table.create_table'))

        new_table = Table(number=int(number), status=status)
        db.session.add(new_table)
        db.session.commit()

        flash("Mesa creada correctamente.", "success")
        return redirect(url_for('table.list_tables'))

    return render_template('tables/create.html')


# =============================
#   EDITAR MESA
# =============================
@table_bp.route('/edit/<int:table_id>', methods=['GET', 'POST'])
@login_required
def edit_table(table_id):
    if current_user.role != "admin":
        flash("No tienes permiso para editar mesas.", "danger")
        return redirect(url_for('table.list_tables'))

    table = Table.query.get_or_404(table_id)

    if request.method == 'POST':
        new_number = request.form.get('number')
        new_status = request.form.get('status')

        if not new_number.isdigit():
            flash("El número debe ser numérico.", "danger")
            return redirect(url_for('table.edit_table', table_id=table_id))

        # Validar duplicados excepto la mesa actual
        existing = Table.query.filter_by(number=new_number).first()
        if existing and existing.id != table.id:
            flash("Ese número ya está registrado en otra mesa.", "danger")
            return redirect(url_for('table.edit_table', table_id=table_id))

        table.number = int(new_number)
        table.status = new_status

        db.session.commit()
        flash("Mesa actualizada correctamente.", "success")
        return redirect(url_for('table.list_tables'))

    return render_template('tables/edit.html', table=table)


# =============================
#   ELIMINAR MESA
# =============================
@table_bp.route('/delete/<int:table_id>', methods=['POST'])
@login_required
def delete_table(table_id):
    if current_user.role != "admin":
        flash("No tienes permiso para eliminar mesas.", "danger")
        return redirect(url_for('table.list_tables'))

    table = Table.query.get_or_404(table_id)

    db.session.delete(table)
    db.session.commit()

    flash("Mesa eliminada correctamente.", "warning")
    return redirect(url_for('table.list_tables'))
