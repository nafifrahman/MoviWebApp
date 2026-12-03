from models import Movie, User, db
from sqlalchemy.exc import SQLAlchemyError


class DataManager:
    def get_users(self):
        statement = db.select(User).order_by(User.id)
        return db.session.execute(statement).scalars().all()

    def create_user(self, name):
        user = User(name=name)
        db.session.add(user)
        self._commit()

    def get_user(self, user_id):
        return db.session.get(User, user_id)

    def get_movies(self, user_id):
        statement = db.select(Movie).where(Movie.user_id == user_id)
        return db.session.execute(statement).scalars().all()

    def add_movie(self, movie):
        db.session.add(movie)
        self._commit()

    def get_movie_for_user(self, user_id, movie_id):
        statement = db.select(Movie).where(
            Movie.id == movie_id,
            Movie.user_id == user_id,
        )
        return db.session.execute(statement).scalar_one_or_none()

    def update_movie(self, user_id, movie_id, new_title):
        movie = self.get_movie_for_user(user_id, movie_id)

        if movie is None:
            return False

        movie.name = new_title
        self._commit()
        return True

    def delete_movie(self, user_id, movie_id):
        movie = self.get_movie_for_user(user_id, movie_id)

        if movie is None:
            return False

        db.session.delete(movie)
        self._commit()
        return True

    def _commit(self):
        try:
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            raise


