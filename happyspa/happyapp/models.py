from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, Text, Enum, DateTime, Numeric, Date, Time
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

class Services(db.Model):
    __tablename__ = 'dichvu'

    id = Column('maDichVu', String(10), primary_key=True)
    name = Column('tenDichVu', String(10), nullable=False)
    description = Column('moTa', Text, nullable=False)
    price = Column('giaDichVu', Numeric(12, 2), nullable=False)
    duration = Column('thoiLuong', Integer, nullable=False)
    status = Column('trangThai', Integer, nullable=False, default=1)

class Employee(db.Model):
    __tablename__ = 'nhanvien'

    id = Column('maNhanVien', String(10), primary_key=True)
    role = Column('chucVu', String(45), nullable=False)
    last_name=Column('ho',String(45), nullable=False)
    first_name=Column('ten', String(45), nullable=False)
    phone = Column('soDienThoai', String(10), nullable=False, unique=True)
    password=Column('matKhau', String(100), nullable=False)

class Customer(db.Model):
    __tablename__ = 'khachhang'
    id = Column('maKhachHang', String(10), primary_key=True)
    last_name = Column('ho', String(45), nullable=False)
    first_name = Column('ten', String(45), nullable=False)
    phone = Column('soDienThoai', String(10), nullable=False, unique=True)

class Booking(db.Model):
    __tablename__ = 'lichdat'

    id = Column('maLichDat', String(10), primary_key=True)
    booking_date = Column('ngayDat', Date, nullable=False)
    start_time = Column('gioBatDau', Time, nullable=False)
    status = Column('trangThai', String(45), nullable=False)
    customer_id = Column('maKhachHang', String(10), ForeignKey('khachhang.maKhachHang'), nullable=False)
    receptionist_id = Column('maLeTan', String(10), nullable=False)
    staff_id = Column('maKyThuatVien', String(10), nullable=True)

class BookingDetail(db.Model):
    __tablename__ = 'chitietlichdat'

    booking_id = Column('maDat', String(10), ForeignKey('lichdat.maLichDat'), primary_key=True)
    service_id = Column('maDichVu', String(10), ForeignKey('dichvu.maDichVu'), primary_key=True)
