from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from models import db
from models.table import Table
from models.dish import Dish
from models.order import Order
from models.order_item import OrderItem

order_bp = Blueprint("orders", __name__, url_prefix="/orders")


# ===========================================================
# LISTAR ÓRDENES
# ===========================================================
@order_bp.route("/")
@login_required
def list_orders():
    orders = Order.query.order_by(Order.id.desc()).all()
    return render_template("orders/list.html", orders=orders)


# ===========================================================
# SELECCIONAR MESA
# ===========================================================
@order_bp.route("/select_table")
@login_required
def select_table():
    tables = Table.query.order_by(Table.number).all()
    return render_template("orders/select_table.html", tables=tables)


# ===========================================================
# CREAR ORDEN NUEVA
# ===========================================================
@order_bp.route("/create/<int:table_id>", methods=["GET", "POST"])
@login_required
def create_order(table_id):
    table = Table.query.get_or_404(table_id)
    dishes = Dish.query.filter_by(available=True).all()

    if request.method == "POST":
        dish_ids = request.form.getlist("dish_id")
        quantities = request.form.getlist("quantity")

        if not dish_ids:
            flash("Debes agregar al menos un platillo.", "warning")
            return redirect(request.url)

        # Crear orden
        new_order = Order(table_id=table_id)
        db.session.add(new_order)
        db.session.commit()

        total = 0

        for dish_id, qty in zip(dish_ids, quantities):
            qty = int(qty)
            if qty <= 0:
                continue

            dish = Dish.query.get(dish_id)
            if not dish:
                continue

            # Crear item
            item = OrderItem(
                order_id=new_order.id,
                dish_id=dish.id,
                quantity=qty
            )
            db.session.add(item)

            total += dish.price * qty

        # Actualizar total
        new_order.total = total

        # Cambiar estado de mesa
        table.status = "Ocupada"

        db.session.commit()

        flash("Orden creada exitosamente.", "success")
        return redirect(url_for("orders.view_order", order_id=new_order.id))

    return render_template("orders/create_order.html", table=table, dishes=dishes)


# ===========================================================
# VER UNA ORDEN
# ===========================================================
@order_bp.route("/view/<int:order_id>")
@login_required
def view_order(order_id):
    order = Order.query.get_or_404(order_id)
    return render_template("orders/view_order.html", order=order)


# ===========================================================
# CERRAR ORDEN
# Cambia estado de mesa a "Pagada" y muestra ticket
# ===========================================================
# CERRAR ORDEN (PAGADA)
@order_bp.route('/close/<int:order_id>')
@login_required
def close_order(order_id):
    order = Order.query.get_or_404(order_id)
    table = order.table

    # Cambiar estado de orden y liberar mesa
    order.status = "Cerrada"
    table.status = "Libre"

    db.session.commit()

    flash("La orden fue pagada y la mesa ahora está libre.", "success")
    return redirect(url_for('orders.ticket', order_id=order.id))



# ===========================================================
# CANCELAR ORDEN
# ===========================================================

@order_bp.route('/cancel/<int:order_id>')
@login_required
def cancel_order(order_id):
    order = Order.query.get_or_404(order_id)
    table = order.table

    # Cambiar estado de la orden
    order.status = "Cancelada"

    # Liberar mesa si estaba ocupada
    table.status = "Libre"

    db.session.commit()

    flash("La orden fue cancelada correctamente.", "warning")
    return redirect(url_for('orders.list_orders'))



# ===========================================================
# TICKET
# ===========================================================
@order_bp.route("/ticket/<int:order_id>")
@login_required
def ticket(order_id):
    order = Order.query.get_or_404(order_id)
    return render_template("orders/ticket.html", order=order)
