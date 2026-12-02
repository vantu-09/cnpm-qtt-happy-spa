from happyapp.models import  User
from happyapp import app, db
import hashlib
from sqlalchemy import func
import cloudinary.uploader


def authenticate(username, password):
    if not username or not password:
        return None

    return User.query.filter(
        User.username.__eq__(username.strip()),
        User.password.__eq__(password.strip())
    ).first()


def add_user(name, username, password, avatar=None):
    u = User(name=name.strip(), username=username.strip(), password=password.strip())
    if avatar:
        res = cloudinary.uploader.upload(avatar)
        u.avatar = res['secure_url']
    db.session.add(u)
    db.session.commit()