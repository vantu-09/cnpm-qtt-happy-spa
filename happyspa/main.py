from flask import request
from flask import Flask, render_template
import math
from happyapp import app as db_app, dao
#-----------------------Nguyên Văn Tú-------------#
app = Flask(
    __name__,
    template_folder="happyapp/templates",
    static_folder="happyapp/static"
)


@app.route("/login", methods=["GET", "POST"])
def login():
    return render_template("login.html")

@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html")


@app.route("/manage")
def manage():
    return render_template("manage.html")

@app.route('/manage_form')
def manage_form():
    return render_template("manage_form.html", errors={}, form_data={}, categories=[])

@app.route('/setting')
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
@app.route('/report')
def report():
    return render_template("report.html")

@app.route('/receipt_service')
def receipt_service():
    return render_template("receipt_service.html")

@app.route('/invoice')
def invoice():
    return render_template('invoice.html')

@app.route('/payment')
def payment():
    return render_template('payment.html')




# ------------------------Trần Anh Quốc--------------------#

@app.route('/services')
def services():
    kw=request.args.get('kw')
    tags=request.args.getlist('tags')
    page=int(request.args.get('page', 1))
    page_size= db_app.config['PAGE_SIZE']
    with db_app.app_context():
        services = dao.load_services(kw=kw,tags=tags, page=page)
        pages=math.ceil(dao.count_services(kw=kw,tags=tags)/page_size)
    return render_template('services.html', services=services, kw=kw, tags=tags, pages=pages, page=page )

@app.route('/booking', methods=['GET', 'POST'])
def booking():
    from flask import request
    from happyapp import app as db_app, dao

    err_msg = None
    msg = None
    selected_dv = request.args.get('ma_dv', '')

    with db_app.app_context():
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

    return render_template('booking.html', services=ds_dich_vu, selected_dv=selected_dv, err_msg=err_msg, msg=msg)

@app.route('/bookings', methods=['GET', 'POST'])
def bookings():
    from flask import request
    from happyapp import app as db_app, dao

    err_msg = None
    msg = None

    with db_app.app_context():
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

@app.route('/customers', methods=['GET', 'POST'])
def customers():
    kw = request.args.get('kw')
    edit_id = request.args.get('edit_id')
    err_msg = None
    msg = None
    edit_customer = None

    with db_app.app_context():
        if request.method == 'POST':
            customer_id = request.form.get('customer_id')
            last_name = request.form.get('last_name')
            first_name = request.form.get('first_name')
            phone = request.form.get('phone')
            try:
                if customer_id:
                    dao.update_customer(customer_id, last_name, first_name, phone)
                    msg = 'Cập nhật thông tin khách hàng thành công!'
                else:
                    dao.add_customer(last_name, first_name, phone)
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
def delete_customer(customer_id):
    err_msg = None
    msg = None

    with db_app.app_context():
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
if __name__ == "__main__":
=======
from flask import request, redirect
from flask import Flask, render_template
import math

from flask_login import login_user, login_required, logout_user

from happyapp import app as db_app, dao, login
from happyapp.utils import role_required
from happyapp import app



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
@app.route('/report')
@role_required("Quản lý")
def report():
    return render_template("report.html")

@app.route('/receipt_service')
@role_required('Quản lý', 'Lễ tân', 'Kỹ thuật viên')
def receipt_service():
    return render_template("receipt_service.html")

@app.route('/invoice')
@role_required('Quản lý', 'Thu ngân')
def invoice():
    return render_template('invoice.html')

@app.route('/payment')
@role_required('Quản lý', 'Thu ngân')
def payment():
    return render_template('payment.html')




# ------------------------Trần Anh Quốc--------------------#

@app.route('/services')
def services():
    kw=request.args.get('kw')
    tags=request.args.getlist('tags')
    page=int(request.args.get('page', 1))
    page_size= db_app.config['PAGE_SIZE']
    with db_app.app_context():
        services = dao.load_services(kw=kw,tags=tags, page=page)
        pages=math.ceil(dao.count_services(kw=kw,tags=tags)/page_size)
    return render_template('services.html', services=services, kw=kw, tags=tags, pages=pages, page=page )

@app.route('/booking', methods=['GET', 'POST'])

def booking():
    from flask import request
    from happyapp import app as db_app, dao

    err_msg = None
    msg = None
    selected_dv = request.args.get('ma_dv', '')

    with db_app.app_context():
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

    return render_template('booking.html', services=ds_dich_vu, selected_dv=selected_dv, err_msg=err_msg, msg=msg)

@app.route('/bookings', methods=['GET', 'POST'])
@role_required('Quản lý', 'Lễ tân')
def bookings():
    from flask import request
    from happyapp import app as db_app, dao

    err_msg = None
    msg = None

    with db_app.app_context():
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

@app.route('/customers', methods=['GET', 'POST'])
@role_required('Quản lý', 'Lễ tân')
def customers():
    kw = request.args.get('kw')
    edit_id = request.args.get('edit_id')
    err_msg = None
    msg = None
    edit_customer = None

    with db_app.app_context():
        if request.method == 'POST':
            customer_id = request.form.get('customer_id')
            last_name = request.form.get('last_name')
            first_name = request.form.get('first_name')
            phone = request.form.get('phone')
            try:
                if customer_id:
                    dao.update_customer(customer_id, last_name, first_name, phone)
                    msg = 'Cập nhật thông tin khách hàng thành công!'
                else:
                    dao.add_customer(last_name, first_name, phone)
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
def delete_customer(customer_id):
    err_msg = None
    msg = None

    with db_app.app_context():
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