import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, abort, flash, redirect, render_template, request, url_for
from flask_wtf.csrf import CSRFProtect

from data_manager import DataManager
from models import Movie, db
from omdb_client import MovieLookupError, fetch_movie
from sqlalchemy.exc import SQLAlchemyError

load_dotenv(Path(__file__).with_name(".env"))

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///movies.db"

Path(app.instance_path).mkdir(parents=True, exist_ok=True)
db.init_app(app)
CSRFProtect(app)

data_manager = DataManager()


@app.cli.command("init-db")
def init_db():
    db.create_all()
    print("Database tables are ready.")


@app.get("/")
def index():
    return render_template("index.html", users=data_manager.get_users())


@app.post("/users")
def create_user():
    name = request.form.get("name", "").strip()

    if not name or len(name) > 100:
        flash("Enter a name between 1 and 100 characters.", "error")
    else:
        data_manager.create_user(name)
        flash("User added.", "success")

    return redirect(url_for("index"), code=303)


@app.get("/users/<int:user_id>/movies")
def get_movies(user_id):
    user = data_manager.get_user(user_id)
    if user is None:
        abort(404)

    movies = data_manager.get_movies(user_id)
    return render_template("movies.html", user=user, movies=movies)


@app.post("/users/<int:user_id>/movies")
def add_movie(user_id):
    if data_manager.get_user(user_id) is None:
        abort(404)

    movies_page = url_for("get_movies", user_id=user_id)
    title = request.form.get("title", "").strip()

    if not title or len(title) > 200:
        flash("Enter a movie title between 1 and 200 characters.", "error")
        return redirect(movies_page, code=303)

    try:
        details = fetch_movie(title)
    except MovieLookupError as error:
        flash(str(error), "error")
        return redirect(movies_page, code=303)

    def optional_value(field):
        value = details.get(field)
        return value if value and value != "N/A" else None

    movie = Movie(
        name=details["Title"],
        director=optional_value("Director"),
        year=optional_value("Year"),
        poster_url=optional_value("Poster"),
        user_id=user_id,
    )

    data_manager.add_movie(movie)
    flash("Movie added.", "success")
    return redirect(movies_page, code=303)


@app.post("/users/<int:user_id>/movies/<int:movie_id>/update")
def update_movie(user_id, movie_id):
    new_title = request.form.get("title", "").strip()
    movies_page = url_for("get_movies", user_id=user_id)

    if not new_title or len(new_title) > 200:
        flash("Enter a movie title between 1 and 200 characters.", "error")
        return redirect(movies_page, code=303)

    updated = data_manager.update_movie(user_id, movie_id, new_title)
    if not updated:
        abort(404)

    flash("Movie title updated.", "success")
    return redirect(movies_page, code=303)


@app.post("/users/<int:user_id>/movies/<int:movie_id>/delete")
def delete_movie(user_id, movie_id):
    deleted = data_manager.delete_movie(user_id, movie_id)
    if not deleted:
        abort(404)

    flash("Movie deleted.", "success")
    return redirect(url_for("get_movies", user_id=user_id), code=303)


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


@app.errorhandler(SQLAlchemyError)
def database_error(error):
    app.logger.exception("Database operation failed.")
    return render_template("500.html"), 500