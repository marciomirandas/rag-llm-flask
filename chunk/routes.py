from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from .factories import make_retrieval_service, make_chunk_service


chunk_bp = Blueprint("chunk", __name__, url_prefix="/chunks", template_folder="templates")


@chunk_bp.route("/new", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        data = {
            "text": request.form.get("text"),
            "source": request.form.get("source") or None,
            "page": int(p) if (p := request.form.get("page")) else None,
            "user": current_user
        }
        make_chunk_service().create_chunk(data)
        return redirect(url_for("chunk.create"))

    return render_template("create_chunk.html")


@chunk_bp.route("/search", methods=["GET", "POST"])
@login_required
def search():
    response = question = None
    if request.method == "POST":
        question = request.form.get("question", "").strip()
        if question:
            response = make_retrieval_service().search(question)

    return render_template("search_chunk.html", response=response, question=question)
