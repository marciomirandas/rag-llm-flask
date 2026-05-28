from core.extensions import db
from flask_login import UserMixin
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError


_hasher = PasswordHasher(time_cost=3, memory_cost=65536, parallelism=4, hash_len=32, salt_len=16)


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255))

    @staticmethod
    def hash_password(plain: str) -> str:
        return _hasher.hash(plain)

    def verify_password(self, plain: str) -> bool:
        try:
            return _hasher.verify(self.password, plain)
        except VerifyMismatchError:
            return False

    def __repr__(self):
        return self.name
