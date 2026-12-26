from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, Text, Enum, DateTime, Numeric, Date, Time, \
    column

from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, Text, Enum, DateTime, Numeric, Date, Time

from enum import Enum as RoleEnum
from flask_login import UserMixin
from happyapp import db, app
from datetime import    datetime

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
    __tablename__ = 'khachhang'
    PREFIX = 'KH'
    id = Column('maKhachHang', String(10), primary_key=True)
    last_name = Column('ho', String(45), nullable=False)
    first_name = Column('ten', String(45), nullable=False)
    phone_number = Column('soDienThoai', String(10), nullable=False, unique=True)
    password = Column('matKhau', String(255), nullable=False)
    email = Column('email', String(100), nullable=False, unique=True)
    role_id = Column(Integer,nullable=False)

    # user_role = Column(Enum(UserRoleEnum), default=UserRoleEnum.KHACHHANG)

    @property
    def name(self):
        return f'{self.last_name} {self.first_name}'.strip()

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
    PREFIX = 'NV'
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
    PREFIX = 'DV'
    id = Column('maDichVu', String(10), primary_key=True)
    name = Column('tenDichVu', String(100), nullable=False)
    description = Column('moTa', Text, nullable=False)
    detail_description = Column('moTaChiTiet', Text, nullable=False)
    price = Column('giaDichVu', Numeric(12, 2), nullable=False)
    duration = Column('thoiLuong', Integer, nullable=False)
    status = Column('trangThai', Integer, nullable=False, default=1)

class Booking(db.Model):
    __tablename__ = 'lichdat'
    PREFIX = 'LD'
    id = Column('maLichDat', String(10), primary_key=True)
    booking_date = Column('ngayDat', Date, nullable=False)
    start_time = Column('gioBatDau', Time, nullable=False)
    status = Column('trangThai', String(45), nullable=False)
    customer_id = Column('maKhachHang', String(10), ForeignKey('khachhang.maKhachHang'), nullable=False)
    receptionist_id = Column('maLeTan', String(10),ForeignKey('nhanvien.maNhanVien'), nullable=False)
    staff_id = Column('maKyThuatVien', String(10),ForeignKey('nhanvien.maNhanVien'), nullable=True)

class BookingDetail(db.Model):
    __tablename__ = 'chitietlichdat'

    booking_id = Column('maDat', String(10), ForeignKey('lichdat.maLichDat'), primary_key=True)
    service_id = Column('maDichVu', String(10), ForeignKey('dichvu.maDichVu'), primary_key=True)


class Receipt(db.Model):
    __tablename__ = 'phieudichvu'
    PREFIX = 'PDV'
    id = Column('maPhieu', String(10), primary_key=True)
    created_date = Column('ngayLapPhieu', DateTime, nullable=False, default=datetime.now)
    note = Column('ghiChu', Text, nullable=True)
    feedback = Column('phanHoi', Text, nullable=True)
    booking_id = Column('maDat', String(10), ForeignKey('lichdat.maLichDat'), nullable=True)
    customer_id = Column('maKhachHang', String(10), ForeignKey('khachhang.maKhachHang'), nullable=False)
    staff_id = Column('maKyThuatVien', String(10), ForeignKey('nhanvien.maNhanVien'), nullable=False)

class ReceiptDetails(db.Model):
    __tablename__ = 'chitietphieudichvu'
    receipt_id = Column('maPhieu', String(10), ForeignKey('phieudichvu.maPhieu'), primary_key=True)
    service_id = Column('maDichVu', String(10), ForeignKey('dichvu.maDichVu'), primary_key=True)
    unit_price = Column('donGia', Numeric(12, 2), nullable=False)

class SystemConfig(db.Model):
    __tablename__ = 'hethong'

    id = Column('maHeThong', String(10), primary_key=True)
    spa_name = Column('tenSpa', String(100), nullable=False)
    vat_rate = Column('thueVAT', Numeric(5, 2), nullable=False, default=8.00)
    max_customers_per_staff = Column('gioiHanKhach', Integer, nullable=False, default=15)
    discount_policy = Column('chinhSachGiamGia', Text, nullable=True)
    manager_id = Column('maQuanLySpa', String(10), ForeignKey('nhanvien.maNhanVien'), nullable=True)

    def __str__(self):
        return f'{self.id} - {self.spa_name}'

class Invoice(db.Model):
    __tablename__ = 'hoadon'
    PREFIX = 'HD'
    id = Column('maHoaDon', String(10), primary_key=True)
    payment_date = Column('ngayThanhToan', DateTime, nullable=False, default=datetime.now)
    payment_method = Column('phuongThucThanhToan', String(45), nullable=False)
    vat = Column('thueVAT', Numeric(5, 2), nullable=False)
    discount = Column('giamGia', Numeric(12, 2), nullable=False, default=0.00)
    total_amount = Column('tongTien', Numeric(12, 2), nullable=False)
    receipt_id = Column('maPhieu', String(10), ForeignKey('phieudichvu.maPhieu'), nullable=False)
    cashier_id = Column('maThuNgan', String(10), ForeignKey('nhanvien.maNhanVien'), nullable=False)