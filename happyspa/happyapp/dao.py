from datetime import time
from idlelib.query import CustomRun

from happyapp.models import User, Services, Employee, Booking, BookingDetail, UserRoleEnum

from flask_login import login_user
from datetime import time, datetime

from happyapp.models import User, Services, Employee, Booking, BookingDetail, Receipt, ReceiptDetails, User, \
    SystemConfig, Invoice

from happyapp import app, db
import hashlib
from sqlalchemy import func, or_
import cloudinary.uploader
from flask_login import current_user
import re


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


def generate_id(model):
    last_record = model.query.order_by(
        func.length(model.id).desc(),
        model.id.desc()
    ).first()

    if not last_record:
        return f"{model.PREFIX}01"

    match = re.match(r'([^\d]+)(\d+)', last_record.id)
    if match:
        prefix, num_str = match.groups()
        next_num = str(int(num_str) + 1).zfill(len(num_str))
        new_id = f"{prefix}{next_num}"

    return new_id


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


def load_manage_services(kw=None, status=None):
    query = Services.query

    if kw:
        kw = kw.strip()
        query = query.filter(or_(
            Services.id.contains(kw),
            Services.name.contains(kw),
            Services.description.contains(kw)
        ))

    if status == 'active':
        query = query.filter(Services.status.__eq__(1))
    elif status == 'inactive':
        query = query.filter(Services.status.__eq__(0))

    return query.order_by(Services.id.asc()).all()


def add_service(service_id, name, description, price, duration, status=1):
    service_id = service_id.strip().upper()
    if Services.query.get(service_id):
        raise ValueError(f'Mã dịch vụ "{service_id}" đã tồn tại!')

    s = Services(
        id=service_id,
        name=name.strip(),
        description=description.strip(),
        price=price,
        duration=duration,
        status=int(status)
    )
    db.session.add(s)
    db.session.commit()
    return s


def update_service(service_id, name, description, price, duration, status=1):
    s = Services.query.get(service_id)
    if not s:
        raise ValueError('Không tìm thấy dịch vụ cần cập nhật!')

    s.name = name.strip()
    s.description = description.strip()
    s.price = price
    s.duration = duration
    s.status = int(status)
    db.session.commit()
    return s


def delete_or_lock_service(service_id):
    s = Services.query.get(service_id)
    if not s:
        return False, 'Không tìm thấy dịch vụ!'

    has_booking = BookingDetail.query.filter(BookingDetail.service_id.__eq__(service_id)).first()
    if has_booking:
        s.status = 0
        db.session.commit()
        return True, f'Dịch vụ "{s.name}" đã phát sinh giao dịch nên đã chuyển sang Ngừng hoạt động.'

    db.session.delete(s)
    db.session.commit()
    return True, f'Đã xóa dịch vụ "{s.name}" thành công!'


def open_service(service_id):
    s = Services.query.get(service_id)
    if not s:
        return False, 'Không tìm thấy dịch vụ!'

    s.status = 1
    db.session.commit()
    return True, f'Đã mở lại dịch vụ "{s.name}"!'


def get_system_config():
    return SystemConfig.query.first()


def update_spa_name(spa_name):
    config = get_system_config()
    if not config:
        raise ValueError('Chưa có bản ghi cấu hình trong bảng hethong!')

    config.spa_name = spa_name.strip()
    db.session.commit()
    return config


def update_vat_rate(vat_rate):
    config = get_system_config()
    if not config:
        raise ValueError('Chưa có bản ghi cấu hình trong bảng hethong!')

    config.vat_rate = vat_rate
    db.session.commit()
    return config


def update_customer_limit(max_customers):
    config = get_system_config()
    if not config:
        raise ValueError('Chưa có bản ghi cấu hình trong bảng hethong!')

    config.max_customers_per_staff = max_customers
    db.session.commit()
    return config


def update_discount_policy(policy_text):
    config = get_system_config()
    if not config:
        raise ValueError('Chưa có bản ghi cấu hình trong bảng hethong!')

    config.discount_policy = policy_text.strip()
    db.session.commit()
    return config


def update_service_price(service_id, new_price):
    s = Services.query.get(service_id)
    if not s:
        raise ValueError('Không tìm thấy dịch vụ cần cập nhật giá!')
    if new_price <= 0:
        raise ValueError('Giá dịch vụ mới phải lớn hơn 0 VND!')

    s.price = new_price
    db.session.commit()
    return s


def load_services(kw=None, tags=None, page=1):
    query = Services.query.filter(Services.status.__eq__(1))

    if kw:
        query = query.filter(or_(Services.name.contains(kw), Services.description.contains(kw)))

    if tags:
        query = query.filter(or_(*[
            or_(Services.name.contains(t), Services.description.contains(t)) for t in tags
        ]))

    page_size = app.config['PAGE_SIZE']
    start = (page - 1) * page_size
    query = query.slice(start, start + page_size)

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


def get_service_by_id(service_id):
    return Services.query.get(service_id)


DEFAULT_SERVICE_IMAGE = 'https://placehold.co/800x500/c98f76/ffffff?text=Happy+Spa'

SERVICE_IMAGES = {
    'DV01': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366648/DV01.jpg',
    'DV02': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366649/DV02.jpg',
    'DV03': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366648/DV03.jpg',
    'DV04': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366649/DV04.jpg',
    'DV05': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366648/DV05.jpg',
    'DV06': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366649/DV06.jpg',
    'DV07': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366649/DV07.jpg',
    'DV08': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366650/DV08.jpg',
    'DV09': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366650/DV09.jpg',
    'DV10': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366650/DV10.jpg',
    'DV11': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366650/DV11.jpg',
    'DV12': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366650/DV12.jpg',
    'DV13': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366651/DV13.jpg',
    'DV14': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366652/DV14.jpg',
    'DV15': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366652/DV15.jpg',
    'DV16': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366653/DV16.jpg',
    'DV17': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366655/DV17.jpg',
    'DV18': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366655/DV18.jpg',
    'DV19': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366655/DV19.jpg',
    'DV20': 'https://res.cloudinary.com/xalupvvp/image/upload/v1798366655/DV20.jpg'
}


def create_customer_user(full_name, phone, email=None):
    parts = full_name.strip().rsplit(' ', 1)
    ho = parts[0] if len(parts) > 1 else ''
    ten = parts[-1]
    phone = phone.strip()

    ma_kh = next_customer_id()
    email = email.strip() if email and email.strip() else None
    if email and User.query.filter(User.email.__eq__(email)).first():
        raise ValueError('Email này đã tồn tại!')

    u = User(
        id=ma_kh,
        first_name=ten,
        last_name=ho,
        phone_number=phone,
        password='123456',
        email=email,
        role_id=UserRoleEnum.KHACHHANG.value
    )
    db.session.add(u)
    db.session.flush()
    return u


def add_booking_customer(ho_ten, sdt, ngay_dat, gio_dat, ma_dv, ma_ktv=None, email=None):
    if len(gio_dat) == 5:
        gio_dat = gio_dat + ':00'
    if gio_dat < '08:00:00' or gio_dat > '20:00:00':
        raise ValueError('Spa chỉ mở cửa từ 08:00 đến 20:00!')

    if ma_ktv:
        daily_count = Booking.query.filter(
            Booking.staff_id.__eq__(ma_ktv),
            Booking.booking_date.__eq__(ngay_dat),
            Booking.status != 'Đã hủy'
        ).count()
        if daily_count >= 5:
            raise ValueError('Kỹ thuật viên này đã đủ tối đa 5 khách trong ngày!')

        existing = Booking.query.filter(
            Booking.staff_id.__eq__(ma_ktv),
            Booking.booking_date.__eq__(ngay_dat),
            Booking.start_time.__eq__(gio_dat),
            Booking.status != 'Đã hủy'
        ).first()
        if existing:
            raise ValueError('Kỹ thuật viên này đã có lịch vào khung giờ đó!')

    sdt = sdt.strip()
    kh = User.query.filter(User.phone_number.__eq__(sdt)).first()
    if not kh:
        kh = create_customer_user(ho_ten, sdt, email=email)

    ma_ld = 'LD%02d' % (Booking.query.count() + 1)
    ld = Booking(
        id=ma_ld,
        booking_date=ngay_dat,
        start_time=gio_dat,
        status='Đã xác nhận' if ma_ktv else 'Chờ xác nhận',
        customer_id=kh.id,
        receptionist_id='NV03',
        staff_id=ma_ktv or None
    )
    db.session.add(ld)
    db.session.flush()

    ct = BookingDetail(booking_id=ma_ld, service_id=ma_dv)
    db.session.add(ct)
    db.session.commit()


def load_staff():
    return Employee.query.filter(Employee.role.__eq__('Kỹ thuật viên')).all()


def load_booking(booking_date=None):
    query = (db.session.query(Booking, User, Services, Employee)
             .join(User, Booking.customer_id.__eq__(User.id))
             .join(BookingDetail, Booking.id.__eq__(BookingDetail.booking_id))
             .join(Services, BookingDetail.service_id.__eq__(Services.id))
             .outerjoin(Employee, Booking.staff_id.__eq__(Employee.id)))

    if booking_date:
        query = query.filter(Booking.booking_date.__eq__(booking_date))

    return query.order_by(Booking.booking_date.desc(), Booking.start_time.asc()).all()


def add_booking(full_name, phone, service_id, staff_id, booking_date, start_time):
    if len(start_time) == 5:
        start_time = start_time + ':00'

    if start_time < '08:00:00' or start_time > '20:00:00':
        raise ValueError('Spa chỉ mở cửa từ 08:00 đến 20:00!')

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

    phone = phone.strip()
    kh = User.query.filter(User.phone_number.__eq__(phone)).first()
    if not kh:
        kh = create_customer_user(full_name, phone)

    booking_id = 'LD%02d' % (Booking.query.count() + 1)
    booking = Booking(
        id=booking_id,
        booking_date=booking_date,
        start_time=start_time,
        status='Đã xác nhận',
        customer_id=kh.id,
        receptionist_id='NV03',
        staff_id=staff_id
    )
    db.session.add(booking)
    db.session.flush()

    detail = BookingDetail(booking_id=booking_id, service_id=service_id)
    db.session.add(detail)
    db.session.commit()


def confirm_booking(booking_id, staff_id):
    b = Booking.query.get(booking_id)
    if not b:
        raise ValueError('Không tìm thấy lịch đặt!')
    if not staff_id:
        raise ValueError('Vui lòng chọn kỹ thuật viên')

    daily_count = Booking.query.filter(
        Booking.staff_id.__eq__(staff_id),
        Booking.booking_date.__eq__(b.booking_date),
        Booking.status != 'Đã hủy',
        Booking.id != booking_id
    ).count()
    if daily_count >= 5:
        raise ValueError('Nhân viên này đã đạt tối đa 5 khách trên ngày')

    existing = Booking.query.filter(
        Booking.staff_id.__eq__(staff_id),
        Booking.booking_date.__eq__(b.booking_date),
        Booking.start_time.__eq__(b.start_time),
        Booking.status != 'Đã hủy',
        Booking.id != booking_id
    ).first()
    if existing:
        raise ValueError('Nhân viên này đã có lịch trùng vào khung giờ đó')

    b.staff_id = staff_id
    b.status = 'Đã xác nhận'
    db.session.commit()


def cancel_booking(booking_id):
    b = Booking.query.get(booking_id)
    if not b:
        raise ValueError('Không tìm thấy lịch đặt!')

    b.status = 'Đã hủy'
    db.session.commit()


def load_customers(kw=None):
    query = User.query
    if kw:
        query = query.filter(or_(
            User.last_name.contains(kw),
            User.first_name.contains(kw),
            User.phone_number.contains(kw)
        ))
    return query.order_by(User.id).all()


def get_customer_by_id(customer_id):
    return User.query.get(customer_id)


def add_customer(ho, ten, phone, email=None):
    phone = phone.strip()
    if User.query.filter(User.phone_number.__eq__(phone)).first():
        raise ValueError('Số điện thoại này đã tồn tại!')

    if not email or not email.strip():
        email = f'{phone}@gmail.com'
    else:
        email = email.strip()

    if User.query.filter(User.email.__eq__(email)).first():
        raise ValueError('Email này đã tồn tại!')

    customer_id = next_customer_id()
    u = User(
        id=customer_id,
        first_name=ten.strip(),
        last_name=ho.strip(),
        phone_number=phone,
        email=email,
        password='123456',
        role_id=UserRoleEnum.KHACHHANG.value
    )
    db.session.add(u)
    db.session.commit()


def next_customer_id():
    last = User.query.order_by(User.id.desc()).first()
    if not last:
        return 'KH01'
    num = int(last.id[2:]) + 1
    return 'KH%02d' % num


def update_customer(customer_id, ho, ten, phone, email=None):
    u = User.query.get(customer_id)
    if not u:
        raise ValueError('Không tìm thấy khách hàng!')

    phone = phone.strip()
    if User.query.filter(User.phone_number.__eq__(phone), User.id != customer_id).first():
        raise ValueError('Số điện thoại này đã được dùng cho khách hàng khác!')

    u.first_name = ten.strip()
    u.last_name = ho.strip()
    u.phone_number = phone
    if email and email.strip():
        u.email = email.strip()
    db.session.commit()


def delete_customer(customer_id):
    u = User.query.get(customer_id)
    if not u:
        raise ValueError('Không tìm thấy khách hàng!')

    if Booking.query.filter(Booking.customer_id.__eq__(customer_id)).first():
        raise ValueError('Không thể xóa khách hàng đã có lịch đặt!')

    db.session.delete(u)
    db.session.commit()


def get_receipt_data_by_customer(kw=None):
    if not kw or not kw.strip():
        raise ValueError('Vui lòng nhập thông tin khách hàng!')

    kw = kw.strip().lower()
    full_name = func.concat(User.last_name, ' ', User.first_name)

    query = (db.session.query(
        User.id,
        full_name.label('user_name'),
        User.phone_number,
        User.email,
        Booking.id.label('booking_id'),
        Booking.start_time,
        Booking.booking_date,
        Employee.id.label('staff_id'),
        func.concat(Employee.last_name, ' ', Employee.first_name).label('staff_name')
    )
    .join(Booking, Booking.customer_id == User.id)
    .join(Employee, Booking.staff_id == Employee.id)
    .outerjoin(Receipt, Receipt.booking_id == Booking.id)
    .outerjoin(Invoice, Invoice.receipt_id == Receipt.id)
    .filter(
        Booking.status.notin_(['Đã hoàn thành', 'Đã hủy']),
        Invoice.id.is_(None),
        or_(
            func.lower(User.first_name).collate('utf8mb3_bin').contains(kw),
            func.lower(User.last_name).collate('utf8mb3_bin').contains(kw),
            func.lower(full_name).collate('utf8mb3_bin').contains(kw),
            User.phone_number.contains(kw)
        )
    ))

    return query.order_by(Booking.booking_date.desc(), Booking.start_time.desc()).first()


def get_services_by_booking(booking_id=None):
    if booking_id:
        query = (db.session.query(Services.id, Services.name, Services.price, Services.duration,
                                  Receipt.id.label('receipt_id'), Receipt.feedback, Receipt.note)
                 .join(BookingDetail, BookingDetail.service_id == Services.id)
                 .outerjoin(Receipt, Receipt.booking_id == BookingDetail.booking_id)
                 .filter(BookingDetail.booking_id == booking_id))

    return query.all()


def update_note_feedback_and_create_receipt(receipt_id, note, fb, booking_id=None, customer_id=None, staff_id=None):
    r = Receipt.query.get(receipt_id) if receipt_id else None

    if not r:
        if not (booking_id and customer_id and staff_id):
            raise ValueError('Thiếu thông tin lịch đặt để tạo phiếu dịch vụ mới!')
        r = save_receipt_and_receipt_detail(booking_id, customer_id, staff_id)

    if fb:
        r.feedback = fb.strip()
    if note:
        r.note = note.strip()

    db.session.add(r)
    db.session.commit()
    return True


def save_receipt_and_receipt_detail(booking_id, customer_id, staff_id):
    r = Receipt.query.filter(Receipt.booking_id == booking_id).first()
    if r:
        return r
    r = Receipt(id=generate_id(Receipt), booking_id=booking_id, customer_id=customer_id, staff_id=staff_id)
    db.session.add(r)
    db.session.flush()

    booking_services = (db.session.query(Services.id, Services.price)
                        .join(BookingDetail, BookingDetail.service_id == Services.id)
                        .filter(BookingDetail.booking_id == booking_id).all())
    for b in booking_services:
        rd = ReceiptDetails(receipt_id=r.id, service_id=b.id, unit_price=b.price)
        db.session.add(rd)
    return r


def save_invoice(receipt_id, cashier_id, payment_method, total_discount, total_all, vat_rate=10.0):
    method_map = {
        'cash': 'Tiền mặt',
        'bank': 'Chuyển khoản',
        'card': 'Thẻ ngân hàng',
        'wallet': 'Ví điện tử'
    }
    method_label = method_map.get(payment_method, 'Tiền mặt')

    inv = Invoice(
        id=generate_id(Invoice),
        payment_date=datetime.now(),
        payment_method=method_label,
        vat=vat_rate,
        discount=total_discount,
        total_amount=total_all,
        receipt_id=receipt_id,
        cashier_id=cashier_id
    )
    db.session.add(inv)
    return inv


def update_booking_status(booking_id, new_status='Đã hoàn thành'):
    booking = Booking.query.get(booking_id)
    if not booking:
        raise ValueError('Không tìm thấy lịch đặt!')
    if booking.status == 'Đã hoàn thành':
        raise ValueError('Hóa đơn này đã được thanh toán!')
    if booking.status == 'Đã hủy':
        raise ValueError('Lịch đặt này đã bị hủy, không thể thanh toán!')

    booking.status = new_status
    return booking


def pay_invoice(booking_id, customer_id, staff_id, cashier_id, payment_method, total_discount, total_all,
                vat_rate=10.0):
    if is_booking(booking_id):
        raise ValueError('Không có hóa đơn để thanh toán! Hóa đơn này đã được thanh toán.')

    update_booking_status(booking_id, 'Đã hoàn thành')
    receipt = save_receipt_and_receipt_detail(booking_id, customer_id, staff_id)
    inv = save_invoice(receipt.id, cashier_id, payment_method, total_discount, total_all, vat_rate)

    db.session.commit()
    return inv.id


def is_booking(booking_id):
    if not booking_id:
        return False

    booking = Booking.query.get(booking_id)
    if booking and booking.status == 'Đã hoàn thành':
        return True

    existing_invoice = (db.session.query(Invoice.id)
                        .join(Receipt, Invoice.receipt_id == Receipt.id)
                        .filter(Receipt.booking_id == booking_id)
                        .first())
    return existing_invoice


def get_invoice_data_by_customer(customer_id):
    query = ((db.session.query(Services.id, Services.name, func.sum(ReceiptDetails.unit_price).label('unit_price'))
              .join(ReceiptDetails, ReceiptDetails.service_id == Services.id).group_by(Services.id))
             .join(Receipt, Receipt.id == ReceiptDetails.receipt_id).filter(Receipt.customer_id == customer_id))
    return query.all()


def get_invoice_data_by_booking(booking_id):
    return (db.session.query(
        Services.id,
        Services.name,
        func.sum(ReceiptDetails.unit_price).label('unit_price')
    )
            .join(ReceiptDetails, ReceiptDetails.service_id == Services.id)
            .join(Receipt, Receipt.id == ReceiptDetails.receipt_id)
            .filter(Receipt.booking_id == booking_id)
            .group_by(Services.id, Services.name)
            .all())


def get_status_invoice(booking_id):
    if not booking_id:
        return 'Chưa thanh toán'

    query = db.session.query(Booking.status).filter(Booking.id == booking_id).first()
    if not query:
        return 'Chưa thanh toán'

    status = query[0]
    if status == 'Đã hoàn thành':
        return 'Đã thanh toán'
    elif status == 'Đã hủy':
        return 'Đã hủy'
    else:
        return 'Chưa thanh toán'


def stats_revenue_by_service(service_id, year=None):
    query = (db.session.query(Services.id, Services.name, func.sum(ReceiptDetails.unit_price))
             .join(ReceiptDetails, ReceiptDetails.service_id == Services.id).group_by(Services.id))

    if year:
        query = (
            query.join(Receipt, ReceiptDetails.receipt_id == Receipt.id)
            .filter(func.extract('year', Receipt.created_date) == year)
        )

    if service_id and service_id != 'all':
        query = query.filter(Services.id == service_id)

    return query.group_by(Services.id, Services.name).order_by(func.sum(ReceiptDetails.unit_price)).all()


def stats_revenue_by_time(time, year=None):
    if not year:
        year = datetime.now().year

    return (db.session.query(func.extract(time, Receipt.created_date), func.sum(ReceiptDetails.unit_price))
            .join(ReceiptDetails, ReceiptDetails.receipt_id == Receipt.id).filter(
        func.extract('year', Receipt.created_date) == year)
            .group_by(func.extract(time, Receipt.created_date)).order_by(
        func.extract(time, Receipt.created_date)).all())


def stats_frequency_by_service(service_id, year=None):
    query = (db.session.query(Services.id, Services.name, func.count(Receipt.id))
             .join(ReceiptDetails, ReceiptDetails.service_id == Services.id)
             .join(Receipt, ReceiptDetails.receipt_id == Receipt.id))

    if year:
        query = query.filter(func.extract('year', Receipt.created_date) == year)

    if service_id and service_id != 'all':
        query = query.filter(Services.id == service_id)

    return query.group_by(Services.id, Services.name).order_by(func.sum(ReceiptDetails.unit_price)).all()


def stats_frequency_by_time(time, year=None):
    if not year:
        year = datetime.now().year

    return (db.session.query(func.extract(time, Receipt.created_date), func.count(Receipt.id))
            .join(ReceiptDetails, ReceiptDetails.receipt_id == Receipt.id).filter(
        func.extract('year', Receipt.created_date) == year)
            .group_by(func.extract(time, Receipt.created_date)).order_by(
        func.extract(time, Receipt.created_date)).all())


def load_customer_pending_bookings(customer_id):
    return (db.session.query(Booking, Services, Employee)
            .join(BookingDetail, Booking.id == BookingDetail.booking_id)
            .join(Services, BookingDetail.service_id == Services.id)
            .outerjoin(Employee, Booking.staff_id == Employee.id)
            .filter(
        Booking.customer_id == customer_id,
        Booking.status.in_(['Chờ xác nhận', 'Đã xác nhận'])
    )
            .order_by(Booking.booking_date.asc(), Booking.start_time.asc())
            .all())


def count_customer_pending_bookings(customer_id):
    return Booking.query.filter(
        Booking.customer_id == customer_id,
        Booking.status.in_(['Chờ xác nhận', 'Đã xác nhận'])
    ).count()


def get_vat():
    vat = db.session.query(SystemConfig.vat_rate).scalar()
    return float(vat)


import re


def get_discount_rules():
    policy = db.session.query(SystemConfig.discount_policy).scalar() or ""
    bill_tiers = []
    booking_percent = 0

    for part in policy.split(';'):
        p = part.strip().lower()

        pct = re.search(r'(\d+(?:[.,]\d+)?)\s*%', p)
        if not pct:
            continue
        percent = float(pct.group(1).replace(',', '.'))

        tr = re.search(r'(\d+(?:[.,]\d+)?)\s*(?:tr|triệu)', p)
        k = re.search(r'(\d+(?:[.,]\d+)?)\s*(?:k|nghìn|ngàn)', p)
        d = re.search(r'(\d{1,3}(?:[.,]\d{3})+|\d+)\s*(?:đ|vnd|vnđ|VNĐ)', p)

        if tr:
            amount = float(tr.group(1).replace(',', '.')) * 1000000
            bill_tiers.append((amount, percent))
        elif k:
            amount = float(k.group(1).replace(',', '.')) * 1000
            bill_tiers.append((amount, percent))
        elif d:
            amount = float(d.group(1).replace('.', '').replace(',', ''))
            bill_tiers.append((amount, percent))
        elif 'đặt lịch' in p:
            booking_percent = percent

    bill_tiers.sort(reverse=True)
    return bill_tiers, booking_percent
