from .models import User
from core.extensions import db

class UserRepository:

    def get_by_email(self, email: str) -> User | None:
        return User.query.filter_by(email=email).first()

    def create(self, name: str, email: str, password: str) -> User:
        user = User(
            name=name,
            email=email,
            password=User.hash_password(password),
        )
        db.session.add(user)
        db.session.commit()
        return user
