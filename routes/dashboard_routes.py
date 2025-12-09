from flask import Blueprint, render_template
from flask_login import login_required
from models import db
from models.order import Order
from models.order_item import OrderItem
from models.table import Table

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/')


@dashboard_bp.route('/')
@login_required
def index():

    # ============================
    #   FILTRAR SOLO ÓRDENES CERRADAS
    # ============================
    closed_orders = Order.query.filter_by(status="Cerrada").all()

    # Total de órdenes válidas
    total_orders = len(closed_orders)

    # Total de ingresos (solo cerradas)
    total_revenue = sum(order.total for order in closed_orders)

    # Mesas ocupadas (solo mesas realmente en uso)
    active_tables = Table.query.filter_by(status="Ocupada").count()

    # Platillos vendidos (solo de órdenes cerradas)
    total_items = (
        db.session.query(db.func.sum(OrderItem.quantity))
        .join(Order)
        .filter(Order.status == "Cerrada")
        .scalar() or 0
    )

    return render_template(
        'dashboard.html',
        total_orders=total_orders,
        total_revenue=total_revenue,
        active_tables=active_tables,
        total_items=total_items
    )
