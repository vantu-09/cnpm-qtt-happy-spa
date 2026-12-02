from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, Text, Enum, DateTime
from enum import Enum as RoleEnum
from flask_login import UserMixin
from happyapp import db, app

class BaseModel(db.Model):
    __abstract__ = True
    id = Column(Integer, primary_key=True, autoincrement=True)

class UserRoleEnum(RoleEnum):
    ADMIN = 1
    USER = 2


class User(BaseModel, UserMixin):
    name = Column(String(50), nullable=False)
    username = Column(String(50), nullable=False, unique=True)
    password = Column(String(100), nullable=False)
    avatar = Column(String(100), default='https://res.cloudinary.com/dxxwcby8l/image/upload/v1647056401/ipmsmnxjydrhpo21xrd8.jpg')
    user_role = Column(Enum(UserRoleEnum), default=UserRoleEnum.USER)