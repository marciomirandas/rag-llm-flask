from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from .repositories import UserRepository
from .services import UserService

user_bp = Blueprint("users", __name__, url_prefix="/users", template_folder="templates")


def _service() -> UserService:
    return UserService(UserRepository())


@user_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        result = _service().register(
            name=request.form.get("name"),
            email=request.form.get("email"),
            password=request.form.get("password"),
        )
        flash(result["message"])
        if result["success"]:
            return redirect(url_for("users.login"))
    return render_template("register.html")


@user_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        result = _service().authenticate(
            email=request.form.get("email"),
            password=request.form.get("senha"),
        )
        if not result["success"]:
            flash(result["message"])
            return redirect(url_for("users.login"))
        login_user(result["user"])
        return redirect(url_for("chunk.create"))
    return render_template("login.html")


@user_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("users.login"))
