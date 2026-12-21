<<<<<<< Updated upstream
from happyapp.models import  User
=======
from datetime import time
from happyapp.models import User, Services, Employee, Customer, Booking, BookingDetail
>>>>>>> Stashed changes
from happyapp import app, db
import hashlib
from sqlalchemy import func
import cloudinary.uploader


def authenticate(username, password):
    if not username or not password:
        return None
    u_str = username.strip()
    p_str = password.strip()

    emp = Employee.query.filter(
        Employee.phone_number == u_str,
        Employee.password == p_str
    ).first()
    if emp:
        return emp

    return User.query.filter(
        User.phone_number == u_str,
        User.password == p_str
    ).first()

def get_account(account_token):
    if not account_token:
        return None
    token = str(account_token)
    if token.startswith('emp:'):
        return Employee.query.get(token.split(':', 1)[1])
    if token.startswith('user:'):
        return User.query.get(token.split(':', 1)[1])
    if token.isdigit():
        return User.query.get(token)
    return None

<<<<<<< Updated upstream
def add_user(name, username, password, avatar=None):
    u = User(name=name.strip(), username=username.strip(), password=password.strip())
    if avatar:
        res = cloudinary.uploader.upload(avatar)
        u.avatar = res['secure_url']
    db.session.add(u)
=======

def load_services(kw=None, tags=None, page=1):
    query = Services.query.filter(Services.status.__eq__(1))

    if kw:
        query = query.filter(or_(Services.name.contains(kw), Services.description.contains(kw)))

    if tags:
        query = query.filter(or_(*([or_(Services.name.contains(t), Services.description.contains(t)) for t in tags])))

    page_size = app.config['PAGE_SIZE']
    start = (page - 1) * page_size
    query =query.slice(start, start + page_size)

    return query.all()

def count_services(kw=None, tags=None):
    query = Services.query.filter(Services.status.__eq__(1))

    if kw:
        query = query.filter(or_(Services.name.contains(kw), Services.description.contains(kw)))

    if tags:
        query = query.filter(or_(*([or_(Services.name.contains(t), Services.description.contains(t)) for t in tags])))

    return query.count()

def load_all_services():
    return Services.query.filter(Services.status.__eq__(1)).all()

def add_booking_customer(ho_ten, sdt, ngay_dat, ma_dv):
    kh = Customer.query.filter(Customer.phone.__eq__(sdt.strip())).first()
    if not kh:
        parts = ho_ten.strip().rsplit(' ', 1)
        ho = parts[0] if len(parts) > 1 else ''
        ten = parts[-1]
        ma_kh = 'KH%02d' % (Customer.query.count() + 1)
        kh = Customer(id=ma_kh, last_name=ho, first_name=ten, phone=sdt.strip())
        db.session.add(kh)
        db.session.flush()

    ma_ld = 'LD%02d' % (Booking.query.count() + 1)
    ld = Booking(
        id=ma_ld,
        booking_date=ngay_dat,
        start_time=time(9, 0),
        status='Chờ xác nhận',
        customer_id=kh.id,
        receptionist_id='NV03'
    )
    db.session.add(ld)
    db.session.flush()

    ct = BookingDetail(booking_id=ma_ld, service_id=ma_dv)
    db.session.add(ct)
    db.session.commit()

def load_staff():
    return Employee.query.filter(Employee.role.__eq__('Kỹ thuật viên')).all()

def load_booking(booking_date=None):
    query = (db.session.query(Booking, Customer, Services, Employee)
             .join(Customer, Booking.customer_id.__eq__(Customer.id))
             .join(BookingDetail, Booking.id.__eq__(BookingDetail.booking_id))
             .join(Services, BookingDetail.service_id.__eq__(Services.id))
             .outerjoin(Employee, Booking.staff_id.__eq__(Employee.id)))

    if booking_date:
        query = query.filter(Booking.booking_date.__eq__(booking_date))

    return query.order_by(Booking.booking_date.desc(), Booking.start_time.asc()).all()

def add_booking(full_name, phone, service_id, staff_id, booking_date, start_time):
    if len(start_time)==5:
        start_time = start_time + ':00'

    daily_count = Booking.query.filter(
        Booking.staff_id.__eq__(staff_id),
        Booking.booking_date.__eq__(booking_date),
        Booking.status != 'Đã hủy'
    ).count()
    if daily_count >= 5:
        raise ValueError('Nhân viên này đã đủ tối đa 5 khách trong ngày!')

    existing = Booking.query.filter(
        Booking.staff_id.__eq__(staff_id),
        Booking.booking_date.__eq__(booking_date),
        Booking.start_time.__eq__(start_time),
        Booking.status != 'Đã hủy'
    ).first()
    if existing:
        raise ValueError('Nhân viên này đã có lịch vào khung giờ đó!')

    customer = Customer.query.filter(Customer.phone.__eq__(phone.strip())).first()
    if not customer:
        parts = full_name.strip().rsplit(' ', 1)
        last_name = parts[0] if len(parts) > 1 else ''
        first_name = parts[-1]
        customer_id = 'KH%02d' % (Customer.query.count() + 1)
        customer = Customer(id=customer_id, last_name=last_name, first_name=first_name, phone=phone.strip())
        db.session.add(customer)
        db.session.flush()

    booking_id = 'LD%02d' % (Booking.query.count() + 1)
    booking = Booking(
        id=booking_id,
        booking_date=booking_date,
        start_time=start_time,
        status='Đã xác nhận',
        customer_id=customer.id,
        receptionist_id='NV03',
        staff_id=staff_id
    )
    db.session.add(booking)
    db.session.flush()

    detail = BookingDetail(booking_id=booking_id, service_id=service_id)
    db.session.add(detail)
    db.session.commit()

def load_customers(kw=None):
    query = Customer.query
    if kw:
        query = query.filter(or_(
            Customer.last_name.contains(kw),
            Customer.first_name.contains(kw),
            Customer.phone.contains(kw)
        ))
    return query.order_by(Customer.id).all()


def get_customer_by_id(customer_id):
    return Customer.query.get(customer_id)


def add_customer(last_name, first_name, phone):
    phone = phone.strip()
    if Customer.query.filter(Customer.phone.__eq__(phone)).first():
        raise ValueError('Số điện thoại này đã tồn tại!')

    customer_id = 'KH%02d' % (Customer.query.count() + 1)
    customer = Customer(
        id=customer_id,
        last_name=last_name.strip(),
        first_name=first_name.strip(),
        phone=phone
    )
    db.session.add(customer)
    db.session.commit()


def update_customer(customer_id, last_name, first_name, phone):
    customer = Customer.query.get(customer_id)
    if not customer:
        raise ValueError('Không tìm thấy khách hàng!')

    phone = phone.strip()
    existing = Customer.query.filter(
        Customer.phone.__eq__(phone),
        Customer.id != customer_id
    ).first()
    if existing:
        raise ValueError('Số điện thoại này đã được dùng cho khách hàng khác!')

    customer.last_name = last_name.strip()
    customer.first_name = first_name.strip()
    customer.phone = phone
    db.session.commit()


def delete_customer(customer_id):
    customer = Customer.query.get(customer_id)
    if not customer:
        raise ValueError('Không tìm thấy khách hàng!')

    if Booking.query.filter(Booking.customer_id.__eq__(customer_id)).first():
        raise ValueError('Không thể xóa khách hàng đã có lịch đặt!')

    db.session.delete(customer)
>>>>>>> Stashed changes
    db.session.commit()