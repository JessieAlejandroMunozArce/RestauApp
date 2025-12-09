from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from models.dish import Dish
from models import db
import os
from werkzeug.utils import secure_filename

dish_bp = Blueprint("dishes", __name__, url_prefix="/dishes")

UPLOAD_FOLDER = "static/uploads"

# LISTAR PLATILLOS
@dish_bp.route("/")
@login_required
def list_dishes():
    dishes = Dish.query.all()
    return render_template("dishes/list.html", dishes=dishes)


# CREAR PLATILLO
@dish_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_dish():
    if request.method == "POST":
        name = request.form["name"]
        description = request.form.get("description", "")
        price = float(request.form["price"])

        image = request.files.get("image")
        filename = None

        if image:
            filename = secure_filename(image.filename)
            image.save(os.path.join(UPLOAD_FOLDER, filename))

        new_dish = Dish(name=name, description=description, price=price, image=filename)
        db.session.add(new_dish)
        db.session.commit()

        flash("Platillo creado correctamente", "success")
        return redirect(url_for("dishes.list_dishes"))

    return render_template("dishes/create.html")


# EDITAR PLATILLO
@dish_bp.route("/edit/<int:dish_id>", methods=["GET", "POST"])
@login_required
def edit_dish(dish_id):
    dish = Dish.query.get_or_404(dish_id)

    if request.method == "POST":
        dish.name = request.form["name"]
        dish.description = request.form.get("description", "")
        dish.price = float(request.form["price"])

        image = request.files.get("image")
        if image:
            filename = secure_filename(image.filename)
            image.save(os.path.join(UPLOAD_FOLDER, filename))
            dish.image = filename

        db.session.commit()

        flash("Platillo actualizado", "success")
        return redirect(url_for("dishes.list_dishes"))

    return render_template("dishes/edit.html", dish=dish)


# BORRAR PLATILLO
@dish_bp.route("/delete/<int:dish_id>")
@login_required
def delete_dish(dish_id):
    dish = Dish.query.get_or_404(dish_id)
    db.session.delete(dish)
    db.session.commit()

    flash("Platillo eliminado", "warning")
    return redirect(url_for("dishes.list_dishes"))
