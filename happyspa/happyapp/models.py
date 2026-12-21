<<<<<<< Updated upstream
from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, Text, Enum, DateTime
=======
from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, Text, Enum, DateTime, Numeric, Date, Time, \
    column
>>>>>>> Stashed changes
from enum import Enum as RoleEnum
from flask_login import UserMixin
from happyapp import db, app

class BaseModel(db.Model):
    __abstract__ = True
    id = Column(Integer, primary_key=True, autoincrement=True)

class UserRoleEnum(RoleEnum):
    QUANLYSPA = 1
    KHACHHANG = 2
    LETAN = 3
    QUANTRIVIEN = 4
    THUNGAN = 5
    KYTHUATVIEN = 6

CHUC_VU_TO_ROLE = {
    'Quản lý': UserRoleEnum.QUANLYSPA,
    'Khách hàng': UserRoleEnum.KHACHHANG,
    'Lễ tân': UserRoleEnum.LETAN,
    'Quản trị viên': UserRoleEnum.QUANTRIVIEN,
    'Thu ngân': UserRoleEnum.THUNGAN,
    'Kỹ thuật viên': UserRoleEnum.KYTHUATVIEN,
}

class User(BaseModel, UserMixin):
<<<<<<< Updated upstream
    name = Column(String(50), nullable=False)
    username = Column(String(50), nullable=False, unique=True)
    password = Column(String(100), nullable=False)
    avatar = Column(String(100), default='https://res.cloudinary.com/dxxwcby8l/image/upload/v1647056401/ipmsmnxjydrhpo21xrd8.jpg')
    user_role = Column(Enum(UserRoleEnum), default=UserRoleEnum.USER)
=======
    id = Column( String(10), primary_key=True)
    first_name = Column(String(45), nullable=False)
    last_name = Column(String(45), nullable=False)
    phone_number = Column(String(10), nullable=False,unique=True)
    password = Column(String(255), nullable=False)
    email = Column(String(100),nullable=False,unique=True)
    role_id = Column(Integer,nullable=False)

    user_role = Column(Enum(UserRoleEnum), default=UserRoleEnum.KHACHHANG)

    def get_id(self):
        return f'user:{self.id}'

    @property
    def role_name(self):
        role_map = {
            UserRoleEnum.QUANLYSPA.value: 'Quản lý',
            UserRoleEnum.KHACHHANG.value: 'Khách hàng',
            UserRoleEnum.LETAN.value: 'Lễ tân',
            UserRoleEnum.QUANTRIVIEN.value: 'Quản trị viên',
            UserRoleEnum.THUNGAN.value: 'Thu ngân',
            UserRoleEnum.KYTHUATVIEN.value: 'Kỹ thuật viên',
        }
        return role_map.get(self.role_id, 'Khách hàng')

    def has_role(self, *roles):
        current = self.role_name.strip().lower()
        return current in {r.strip().lower() for r in roles}

    def __str__(self):
        return f'{self.first_name} {self.last_name}'


class Employee(db.Model, UserMixin):
    __tablename__ = 'nhanvien'

    id = Column('maNhanVien', String(10), primary_key=True)
    role = Column(
        'chucVu',
        Enum('Quản lý', 'Quản trị viên', 'Lễ tân', 'Thu ngân', 'Kỹ thuật viên', name='chucvu_enum'),
        nullable=False,
        default='Kỹ thuật viên'
    )
    last_name = Column('ho', String(45), nullable=False)
    first_name = Column('ten', String(45), nullable=False)
    phone_number = Column('soDienThoai', String(10), nullable=False, unique=True)
    password = Column('matKhau', String(255), nullable=False)
    role_id = Column(Integer, nullable=False)

    def get_id(self):
        return f'emp:{self.id}'

    @property
    def name(self):
        return f'{self.last_name} {self.first_name}'.strip()

    @property
    def username(self):
        return self.phone_number

    @property
    def role_name(self):
        return (self.role or '').strip()

    def has_role(self, *roles):
        current = self.role_name.lower()
        return current in {r.strip().lower() for r in roles}

    def __str__(self):
        return self.name

class Services(db.Model):
    __tablename__ = 'dichvu'

    id = Column('maDichVu', String(10), primary_key=True)
    name = Column('tenDichVu', String(10), nullable=False)
    description = Column('moTa', Text, nullable=False)
    price = Column('giaDichVu', Numeric(12, 2), nullable=False)
    duration = Column('thoiLuong', Integer, nullable=False)
    status = Column('trangThai', Integer, nullable=False, default=1)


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
>>>>>>> Stashed changes
