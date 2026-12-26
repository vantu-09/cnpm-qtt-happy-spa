import traceback

from flask import request, redirect,session
from flask import Flask, render_template
import math

from flask_login import login_user, login_required, logout_user

from happyapp import app as db_app, dao, login
from happyapp.utils import role_required
from happyapp import app,utils


#-----------------------Nguyên Văn Tú-------------#


@login.user_loader
def load_user(account_token):
    return dao.get_account(account_token)


@app.route("/login", methods=["GET"])
def login_view():
    return render_template("login.html")

@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login_process():
    username = request.form.get("username")
    password = request.form.get("password")
    remember = bool(request.form.get("remember"))

    u = dao.authenticate(username=username, password=password)
    print("DEBUG LOGIN:", username, "=> USER:", u)

    if u:
        login_user(user=u, remember=remember)
        next_url = request.args.get("next")
        return redirect(next_url if next_url else "/")

    return render_template("login.html", err_msg="Số điện thoại hoặc mật khẩu không đúng!")

@app.route("/logout")
@login_required
def logout_view():
    logout_user()
    return redirect("/index")

@app.route("/manage")
@role_required('Quản lý')
def manage():
    return render_template("manage.html")

@app.route('/manage_form')
def manage_form():
    return render_template("manage_form.html", errors={}, form_data={}, categories=[])

@app.route('/setting')
@role_required('Quản lý')
def setting():
    sample_config = {
        'vat_rate': 8.0,
        'max_customers_per_staff': 5,
        'discount_name': 'Ưu đãi cuối tuần',
        'discount_rate': 10.0,
        'discount_min_amount': 500000,
        'discount_active': True,
        'updated_date': None
    }
    return render_template("setting.html", errors={}, config=sample_config, services=[], kw="")

#------------------Võ Trọng Tú-------------------
@app.route('/stats', methods = ['get'])
@role_required("Quản lý")
def stats():
    err_msg=None
    revenue_times = revenue_service= frequency_service= frequency_times=[]
    services=dao.load_all_services()

    if request.args:
        stats_type = request.args.get('stats_type')
        service_id = request.args.get('service_id')
        time = request.args.get('time')
        year = request.args.get('year')

        if not service_id and not time:
            err_msg = 'Vui lòng chọn điền kiện thống kê!'
        elif stats_type == 'revenue':
            if service_id:
                revenue_service = dao.stats_revenue_by_service(service_id, year)
            else:
                revenue_times = dao.stats_revenue_by_time(time, year)
        else:
            if service_id:
                frequency_service = dao.stats_frequency_by_service(service_id, year)
            else:
                frequency_times = dao.stats_frequency_by_time(time, year)

    return render_template("stats.html", services=services,err_msg=err_msg,
                           revenue_service=revenue_service,revenue_times=revenue_times,
                           frequency_service=frequency_service, frequency_times=frequency_times)

@app.route('/receipt_service', methods=['GET', 'POST'])
@role_required('Kỹ thuật viên')
def receipt_service():
    err_msg = success_msg = receipts =None
    staffs = dao.load_staff()
    services_booking=[]
    fb = request.form.get('fb')
    note = request.form.get('note')

    if request.args:
        kw=(request.args.get('kw' , '')).strip()
        try:
            receipts=dao.get_receipt_data_by_customer(kw)
            if receipts and receipts.booking_id:
                services_booking = dao.get_services_by_booking(receipts.booking_id)
                if request.method == 'POST' and services_booking:
                    if dao.update_receipt_note_feedback(services_booking[0].receipt_id, note, fb):
                        success_msg = 'Lưu phản hồi thành công!'
                        services_booking = dao.get_services_by_booking(receipts.booking_id)
            else:
                err_msg='khách hàng chưa đặt lịch!'
        except ValueError as ex:
            err_msg=str(ex)

    return render_template("receipt_service.html", err_msg=err_msg, receipts=receipts,
                           staffs=staffs, services_booking=services_booking, success_msg=success_msg)

@app.route('/invoice')
@role_required( 'Thu ngân')
def invoice():
    return render_template('invoice.html')



@app.route('/cart')
@role_required('Khách hàng')
def cart():
    return render_template('cart.html')

@app.route('/api/carts', methods=['post'])
def add_to_cart():
    cart = session.get('cart')
    if not cart:
        cart = {}

    id = str(request.json.get('id'))
    if id in cart:
        cart[id]["quantity"] += 1
    else:
        cart[id] = {
            "id": id,
            "name": request.json.get('name'),
            "price": request.json.get('price'),
            "quantity": 1
        }

    session['cart'] = cart

    return utils.count_cart(cart)


@app.route('/api/carts/<product_id>', methods=['put'])
def update_cart(product_id):
    cart = session.get('cart')

    if cart and product_id in cart:
        cart[product_id]['quantity'] = int(request.json.get('quantity', cart[product_id]['quantity']))

        session['cart'] = cart

    return utils.count_cart(cart)

@app.route('/api/carts/<product_id>', methods=['delete'])
def delete_cart(product_id):
    cart = session.get('cart')

    if cart and product_id in cart:
        del cart[product_id]

        session['cart'] = cart

    return utils.count_cart(cart)

# ------------------------Trần Anh Quốc--------------------#

@app.route('/services')
def services():
    kw = request.args.get('kw')
    tags = request.args.getlist('tags')
    page = int(request.args.get('page', 1))
    page_size = app.config['PAGE_SIZE']

    ds_dich_vu = dao.load_services(kw=kw, tags=tags, page=page)
    pages = math.ceil(dao.count_services(kw=kw, tags=tags) / page_size)

    return render_template('services.html',
                           services=ds_dich_vu,
                           kw=kw,
                           tags=tags,
                           pages=pages,
                           page=page)

@app.route('/services/<service_id>')
def service_detail(service_id):
    s = dao.get_service_by_id(service_id)
    if not s:
        return redirect('/services')
    image_url=dao.SERVICE_IMAGES.get(s.id, dao.DEFAULT_SERVICE_IMAGE)
    return render_template('detail_service.html',s=s, image_url=image_url)

@app.route('/booking', methods=['GET', 'POST'])
def booking():
    err_msg = None
    msg = None
    selected_dv = request.args.get('ma_dv', '')

    if request.method == 'POST':
        ho_ten = request.form.get('ho_ten')
        sdt = request.form.get('sdt')
        ngay_dat = request.form.get('ngay_dat')
        ma_dv = request.form.get('ma_dv')
        selected_dv = ma_dv

        try:
            dao.add_booking_customer(ho_ten=ho_ten, sdt=sdt, ngay_dat=ngay_dat, ma_dv=ma_dv)
            msg = 'Đặt lịch thành công!'
        except Exception as ex:
            err_msg = str(ex)

    ds_dich_vu = dao.load_all_services()
    return render_template('booking.html',
                           services=ds_dich_vu,
                           selected_dv=selected_dv,
                           err_msg=err_msg,
                           msg=msg)

@app.route('/bookings', methods=['GET', 'POST'])
@role_required('Quản lý', 'Lễ tân')
def bookings():
    err_msg = None
    msg = None

    if request.method == 'POST':
        try:
            dao.add_booking(
                full_name=request.form.get('full_name'),
                phone=request.form.get('phone'),
                service_id=request.form.get('service_id'),
                staff_id=request.form.get('staff_id'),
                booking_date=request.form.get('booking_date'),
                start_time=request.form.get('start_time')
            )
            msg = 'Lập lịch đặt và xác nhận thành công!'
        except Exception as ex:
            err_msg = str(ex)

    services = dao.load_all_services()
    staff = dao.load_staff()
    booking_list = dao.load_booking()

    return render_template('booking_list.html',
                           services=services,
                           staff=staff,
                           bookings=booking_list,
                           err_msg=err_msg,
                           msg=msg)

@app.route('/bookings/confirm/<booking_id>', methods=['POST'])
@role_required('Quản lý', 'Lễ Tân')
def confirm_booking(booking_id):
    err_msg = None
    msg = None
    staff_id = request.form.get('staff_id')

    try:
        dao.confirm_booking(booking_id, staff_id)
        msg = f'Đã xác nhận lịch đặt {booking_id}!'
    except Exception as ex:
        err_msg = str(ex)

    return render_template('booking_list.html',
                           services=dao.load_all_services(),
                           staff=dao.load_staff(),
                           bookings=dao.load_booking(),
                           err_msg=err_msg,
                           msg=msg)

@app.route('/bookings/cancel/<booking_id>')
@role_required('Quản lý', 'Lễ Tân')
def cancel_booking(booking_id):
    err_msg = None
    msg= None

    try:
        dao.cancel_booking(booking_id)
        msg = f'Đã hủy lịch {booking_id}!'
    except Exception as ex:
        err_msg = str(ex)

    return render_template('booking_list.html',
                           services=dao.load_all_services(),
                           staff=dao.load_staff(),
                           bookings=dao.load_booking(),
                           err_msg=err_msg,
                           msg=msg)

@app.route('/customers', methods=['GET', 'POST'])
@role_required('Quản lý', 'Lễ tân')
def customers():
    kw = request.args.get('kw')
    edit_id = request.args.get('edit_id')
    err_msg = None
    msg = None
    edit_customer = None

    if request.method == 'POST':
        customer_id = request.form.get('customer_id')
        ho = request.form.get('ho')
        ten = request.form.get('ten')
        phone = request.form.get('phone')
        email = request.form.get('email')
        try:
            if customer_id:
                dao.update_customer(customer_id, ho, ten, phone, email)
                msg = 'Cập nhật thông tin khách hàng thành công!'
            else:
                dao.add_customer(ho, ten, phone, email)
                msg = 'Thêm khách hàng thành công!'
        except Exception as ex:
            err_msg = str(ex)

    if edit_id:
        edit_customer = dao.get_customer_by_id(edit_id)

    customer_list = dao.load_customers(kw=kw)
    return render_template('manage_customer.html',
                           customers=customer_list,
                           edit_customer=edit_customer,
                           kw=kw,
                           err_msg=err_msg,
                           msg=msg)

@app.route('/customers/delete/<customer_id>')
@role_required('Quản lý', 'Lễ tân')
def delete_customer(customer_id):
    err_msg = None
    msg = None

    try:
        dao.delete_customer(customer_id)
        msg = 'Xóa khách hàng thành công!'
    except Exception as ex:
        err_msg = str(ex)

    customer_list = dao.load_customers()
    return render_template('manage_customer.html',
                           customers=customer_list,
                           edit_customer=None,
                           kw=None,
                           err_msg=err_msg,
                           msg=msg)

if __name__ == '__main__':
    with app.app_context():
        from happyapp import admin
    app.run(debug=True)