import traceback
from decimal import Decimal, InvalidOperation
from datetime import datetime
from flask import request, redirect, session, flash, url_for
from flask import Flask, render_template
from sqlalchemy.exc import SQLAlchemyError
import math

from flask_login import login_user, login_required, logout_user, current_user

from happyapp import app as db_app, dao, login, db
from happyapp.utils import role_required
from happyapp import app
from happyapp.models import Invoice, SystemConfig


@login.user_loader
def load_user(account_token):
    return dao.get_account(account_token)


@app.route("/login", methods=["GET"])
def login_view():
    return render_template("login.html")


@app.route("/")
@app.route("/index")
def index():
    kw = request.args.get("kw")
    if kw:
        ds_dich_vu = dao.load_services(kw=kw, page=1)[:3]
    else:
        ds_dich_vu = dao.load_all_services()[:3]
    return render_template("index.html",
                           products=ds_dich_vu,
                           service_images=dao.SERVICE_IMAGES,
                           default_image=dao.DEFAULT_SERVICE_IMAGE,
                           pages=0)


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
@role_required("Quản lý", "Quản trị viên")
def manage():
    kw = request.args.get("kw", "").strip()
    status = request.args.get("status", "").strip()
    db_error = None
    services = []

    try:
        services = dao.load_manage_services(kw=kw, status=status)
    except SQLAlchemyError:
        db_error = "Không thể kết nối cơ sở dữ liệu. Vui lòng thử lại sau."

    return render_template(
        "manage.html",
        services=services,
        kw=kw,
        status=status,
        db_error=db_error
    )


@app.route("/manage_form", methods=["GET", "POST"])
@app.route("/manage_form/<service_id>", methods=["GET", "POST"])
@role_required("Quản lý", "Quản trị viên")
def manage_form(service_id=None):
    service = dao.get_service_by_id(service_id) if service_id else None
    if service_id and not service:
        flash("Không tìm thấy dịch vụ cần chỉnh sửa!", "danger")
        return redirect(url_for("manage"))

    errors = {}
    form_data = {
        "id": service.id if service else "",
        "name": service.name if service else "",
        "price": int(service.price) if service else "",
        "duration": service.duration if service else "",
        "description": service.description if service else "",
        "status": str(service.status) if service else "1"
    }

    if request.method == "POST":
        form_data = {
            "id": service.id if service else request.form.get("id", "").strip().upper(),
            "name": request.form.get("name", "").strip(),
            "price": request.form.get("price", "").strip(),
            "duration": request.form.get("duration", "").strip(),
            "description": request.form.get("description", "").strip(),
            "status": request.form.get("status", "1")
        }

        price_val = None
        duration_val = None

        if not form_data["id"]:
            errors["id"] = "Vui lòng nhập mã dịch vụ."
        elif len(form_data["id"]) > 10:
            errors["id"] = "Mã dịch vụ tối đa 10 ký tự."

        if not form_data["name"]:
            errors["name"] = "Vui lòng nhập tên dịch vụ."

        if not form_data["description"]:
            errors["description"] = "Vui lòng nhập mô tả dịch vụ."

        try:
            price_val = float(form_data["price"].replace(".", "").replace(",", ""))
            if price_val <= 0:
                errors["price"] = "Giá dịch vụ phải lớn hơn 0."
        except ValueError:
            errors["price"] = "Giá dịch vụ không hợp lệ."

        try:
            duration_val = int(form_data["duration"])
            if duration_val <= 0:
                errors["duration"] = "Thời gian thực hiện phải lớn hơn 0 phút."
        except ValueError:
            errors["duration"] = "Thời gian thực hiện phải là số nguyên (phút)."

        if not errors:
            try:
                if service:
                    dao.update_service(
                        service_id=service.id,
                        name=form_data["name"],
                        description=form_data["description"],
                        price=price_val,
                        duration=duration_val,
                        status=form_data["status"]
                    )
                    flash(f'Cập nhật dịch vụ "{form_data["name"]}" thành công!', "success")
                else:
                    dao.add_service(
                        service_id=form_data["id"],
                        name=form_data["name"],
                        description=form_data["description"],
                        price=price_val,
                        duration=duration_val,
                        status=form_data["status"]
                    )
                    flash(f'Thêm mới dịch vụ "{form_data["name"]}" thành công!', "success")
                return redirect(url_for("manage"))
            except Exception as ex:
                errors["common"] = str(ex)

    return render_template(
        "manage_form.html",
        service=service,
        form_data=form_data,
        errors=errors
    )


@app.route("/manage/delete/<service_id>", methods=["POST"])
@role_required("Quản lý", "Quản trị viên")
def manage_delete(service_id):
    try:
        ok, msg = dao.delete_or_lock_service(service_id)
        flash(msg, "success" if ok else "danger")
    except SQLAlchemyError:
        flash("Mất kết nối cơ sở dữ liệu. Vui lòng thử lại sau.", "danger")
    return redirect(url_for("manage"))


@app.route("/manage/open/<service_id>", methods=["POST"])
@role_required("Quản lý", "Quản trị viên")
def manage_open(service_id):
    try:
        ok, msg = dao.open_service(service_id)
        flash(msg, "success" if ok else "danger")
    except SQLAlchemyError:
        flash("Mất kết nối cơ sở dữ liệu. Vui lòng thử lại sau.", "danger")
    return redirect(url_for("manage"))


def render_setting_page(kw="", errors=None, form_data=None):
    db_error = None
    config = None
    services = []

    try:
        config = dao.get_system_config()
        services = dao.load_manage_services(kw=kw)
    except SQLAlchemyError:
        db_error = "Không thể kết nối cơ sở dữ liệu. Vui lòng thử lại sau."

    return render_template(
        "setting.html",
        config=config,
        services=services,
        kw=kw,
        errors=errors or {},
        form_data=form_data or {},
        db_error=db_error
    )


@app.route("/setting")
@role_required("Quản lý", "Quản trị viên")
def setting():
    kw = request.args.get("kw", "").strip()
    return render_setting_page(kw=kw)


@app.route("/setting/spa-name", methods=["POST"])
@role_required("Quản lý", "Quản trị viên")
def setting_spa_name():
    spa_name = request.form.get("spa_name", "").strip()
    errors = {}

    if not spa_name:
        errors["spa_name"] = "Vui lòng nhập tên Spa."
    elif len(spa_name) > 100:
        errors["spa_name"] = "Tên Spa tối đa 100 ký tự."

    if errors:
        return render_setting_page(errors=errors, form_data={"spa_name": spa_name})

    try:
        dao.update_spa_name(spa_name)
        flash(f'Đã cập nhật tên Spa thành "{spa_name}".', "success")
    except ValueError as ex:
        flash(str(ex), "danger")
    except SQLAlchemyError:
        flash("Mất kết nối cơ sở dữ liệu. Vui lòng thử lại sau.", "danger")
    return redirect(url_for("setting"))


@app.route("/setting/vat", methods=["POST"])
@role_required("Quản lý", "Quản trị viên")
def setting_vat():
    raw_vat = request.form.get("vat_rate", "").strip()
    errors = {}
    vat_val = None

    if not raw_vat:
        errors["vat_rate"] = "Vui lòng nhập thuế suất VAT."
    else:
        try:
            vat_val = Decimal(raw_vat.replace(",", "."))
            if vat_val < 0 or vat_val > 100:
                errors["vat_rate"] = "Thuế VAT phải từ 0% đến 100%."
            else:
                vat_val = vat_val.quantize(Decimal("0.01"))
        except InvalidOperation:
            errors["vat_rate"] = "Định dạng thuế VAT không hợp lệ."

    if errors:
        return render_setting_page(errors=errors, form_data={"vat_rate": raw_vat})

    try:
        dao.update_vat_rate(vat_val)
        flash(f"Đã cập nhật thuế VAT hệ thống thành {vat_val:.2f}%.", "success")
    except ValueError as ex:
        flash(str(ex), "danger")
    except SQLAlchemyError:
        flash("Mất kết nối cơ sở dữ liệu. Vui lòng thử lại sau.", "danger")
    return redirect(url_for("setting"))


@app.route("/setting/limit", methods=["POST"])
@role_required("Quản lý", "Quản trị viên")
def setting_limit():
    raw_limit = request.form.get("max_customers_per_staff", "").strip()
    errors = {}
    limit_val = None

    if not raw_limit:
        errors["max_customers_per_staff"] = "Vui lòng nhập số khách tối đa."
    else:
        try:
            limit_val = int(raw_limit)
            if limit_val <= 0:
                errors["max_customers_per_staff"] = "Số khách tối đa phải lớn hơn 0."
        except ValueError:
            errors["max_customers_per_staff"] = "Số khách tối đa phải là số nguyên."

    if errors:
        return render_setting_page(errors=errors, form_data={"max_customers_per_staff": raw_limit})

    try:
        dao.update_customer_limit(limit_val)
        flash(f"Đã cập nhật giới hạn phục vụ thành {limit_val} khách/ngày/nhân viên.", "success")
    except ValueError as ex:
        flash(str(ex), "danger")
    except SQLAlchemyError:
        flash("Mất kết nối cơ sở dữ liệu. Vui lòng thử lại sau.", "danger")
    return redirect(url_for("setting"))


@app.route("/setting/discount", methods=["POST"])
@role_required("Quản lý", "Quản trị viên")
def setting_discount():
    policy_text = request.form.get("discount_policy", "").strip()
    errors = {}

    if not policy_text:
        errors["discount_policy"] = "Vui lòng nhập nội dung chính sách giảm giá."

    if errors:
        return render_setting_page(errors=errors, form_data={"discount_policy": policy_text})

    try:
        dao.update_discount_policy(policy_text)
        flash("Đã cập nhật chính sách giảm giá thành công!", "success")
    except ValueError as ex:
        flash(str(ex), "danger")
    except SQLAlchemyError:
        flash("Mất kết nối cơ sở dữ liệu. Vui lòng thử lại sau.", "danger")
    return redirect(url_for("setting"))


@app.route("/setting/service-price/<service_id>", methods=["POST"])
@role_required("Quản lý", "Quản trị viên")
def setting_service_price(service_id):
    raw_price = request.form.get("new_price", "").strip()
    kw = request.form.get("kw", "").strip()

    try:
        new_price = Decimal(raw_price.replace(",", "."))
        if new_price <= 0:
            raise ValueError("Giá dịch vụ mới phải lớn hơn 0 VND!")
        new_price = new_price.quantize(Decimal("0.01"))
        s = dao.update_service_price(service_id, new_price)
        formatted = f"{new_price:,.0f}".replace(",", ".")
        flash(f'Đã cập nhật giá dịch vụ "{s.name}" thành {formatted} VND.', "success")
    except InvalidOperation:
        flash("Định dạng giá tiền không hợp lệ.", "danger")
    except ValueError as ex:
        flash(str(ex), "danger")
    except SQLAlchemyError:
        flash("Mất kết nối cơ sở dữ liệu. Vui lòng thử lại sau.", "danger")

    target_url = url_for("setting", kw=kw) if kw else url_for("setting")
    return redirect(target_url + "#service-pricing")


@app.route('/stats', methods=['get'])
@role_required("Quản lý")
def stats():
    err_msg = None
    revenue_times = revenue_service = frequency_service = frequency_times = []
    services = dao.load_all_services()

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

    return render_template("stats.html", services=services, err_msg=err_msg,
                           revenue_service=revenue_service, revenue_times=revenue_times,
                           frequency_service=frequency_service, frequency_times=frequency_times)


@app.route('/receipt_service', methods=['GET', 'POST'])
@role_required('Kỹ thuật viên', 'Quản lý')
def receipt_service():
    err_msg = success_msg = receipts = None
    staffs = dao.load_staff()
    services_booking = []
    fb = request.form.get('fb')
    note = request.form.get('note')

    if request.args:
        kw = (request.args.get('kw', '')).strip()
        try:
            receipts = dao.get_receipt_data_by_customer(kw)
            if receipts and receipts.booking_id:
                services_booking = dao.get_services_by_booking(receipts.booking_id)
                if request.method == 'POST' and services_booking:
                    if dao.update_note_feedback_and_create_receipt(receipt_id=services_booking[0].receipt_id,
                                                                   note=note,
                                                                   fb=fb,
                                                                   booking_id=receipts.booking_id,
                                                                   customer_id=receipts.id,
                                                                   staff_id=receipts.staff_id):
                        success_msg = 'Lưu phản hồi thành công!'
                        services_booking = dao.get_services_by_booking(receipts.booking_id)
            else:
                err_msg = 'Khách hàng chưa đặt lịch hoặc lịch đặt đã hoàn thành/hủy!'
        except ValueError as ex:
            err_msg = str(ex)

    return render_template("receipt_service.html", err_msg=err_msg, receipts=receipts,
                           staffs=staffs, services_booking=services_booking, success_msg=success_msg)


@app.route('/invoice', methods=['GET', 'POST'])
@role_required('Thu ngân', 'Quản lý')
def invoice():
    err_msg = success_msg = customer = None
    services = []
    invoice_id = dao.generate_id(Invoice)
    total_all = 0
    total_discount = 0
    date_now = datetime.now().date()
    kw = (request.args.get('kw'))
    status = 'Chưa thanh toán'

    if request.args:
        try:
            customer = dao.get_receipt_data_by_customer(kw)
            if not customer:
                err_msg = 'Không có hóa đơn để thanh toán! (Khách hàng chưa đặt lịch hoặc đã thanh toán)'
            else:
                status = dao.get_status_invoice(customer.booking_id)
                raw_services = dao.get_invoice_data_by_booking(customer.booking_id)
                if not raw_services:
                    err_msg = 'Khách hàng chưa có phiếu dịch vụ để thanh toán!'
                    customer = None

                bill_tiers, booking_percent = dao.get_discount_rules()
                vat_rate = dao.get_vat()
                for s in raw_services:
                    price = float(s.unit_price)
                    discount_percent = 0

                    for min_amount, percent in bill_tiers:
                        if price >= min_amount:
                            discount_percent = percent
                            break
                    if discount_percent == 0 and customer.booking_id:
                        discount_percent = booking_percent

                    discount = price * (discount_percent / 100)
                    vat = (price - discount) * (vat_rate / 100)
                    total = price - discount + vat
                    total_discount += discount
                    total_all += total

                    services.append({
                        'id': s.id,
                        'name': s.name,
                        'price': price,
                        'discount': discount,
                        'vat': vat,
                        'total': total
                    })
        except ValueError as ex:
            err_msg = str(ex)

    if request.method == 'POST' and not err_msg:
        payment_method = request.form.get('payment')
        if not customer or not services:
            err_msg = 'Không có hóa đơn thanh toán!'
        elif not payment_method:
            err_msg = 'Vui lòng chọn phương thức thanh toán!'
        else:
            try:
                inv_id = dao.pay_invoice(booking_id=customer.booking_id,
                                         customer_id=customer.id,
                                         staff_id=customer.staff_id,
                                         cashier_id=current_user.id,
                                         payment_method=payment_method,
                                         total_discount=total_discount,
                                         total_all=total_all)
                invoice_id = inv_id
                status = dao.get_status_invoice(customer.booking_id)
                success_msg = 'Lưu hóa đơn thành công'
            except ValueError as ex:
                db.session.rollback()
                err_msg = str(ex)
            except Exception as ex:
                db.session.rollback()
                err_msg = 'Lưu hóa đơn thất bại: ' + str(ex)

    return render_template('invoice.html', date_now=date_now, err_msg=err_msg,
                           customer=customer, services=services, total_all=total_all, status=status,
                           success_msg=success_msg, invoice_id=invoice_id)


@app.route('/schedule')
@role_required('Khách hàng')
def schedule():
    schedules = dao.load_customer_pending_bookings(current_user.id)
    return render_template('schedule.html', schedules=schedules)


@app.context_processor
def common_response():
    pending_booking_count = 0
    if current_user.is_authenticated and current_user.has_role('Khách hàng'):
        pending_booking_count = dao.count_customer_pending_bookings(current_user.id)
    return {
        'pending_booking_count': pending_booking_count
    }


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
    image_url = dao.SERVICE_IMAGES.get(s.id, dao.DEFAULT_SERVICE_IMAGE)
    return render_template('detail_service.html', s=s, image_url=image_url)


@app.route('/booking', methods=['GET', 'POST'])
def booking():
    err_msg = None
    msg = None
    selected_dv = request.args.get('ma_dv', '')

    if request.method == 'POST':
        if current_user.is_authenticated and current_user.has_role('Khách hàng'):
            ho_ten = f'{current_user.last_name} {current_user.first_name}'.strip()
            sdt = current_user.phone_number
            email = current_user.email
        else:
            ho_ten = request.form.get('ho_ten')
            sdt = request.form.get('sdt')
            email = request.form.get('email') or None
        ngay_dat = request.form.get('ngay_dat')
        gio_dat = request.form.get('gio_dat')
        ma_dv = request.form.get('ma_dv')
        ma_ktv = request.form.get('ma_ktv') or None
        selected_dv = ma_dv

        try:
            dao.add_booking_customer(ho_ten=ho_ten,
                                     sdt=sdt,
                                     ngay_dat=ngay_dat,
                                     gio_dat=gio_dat,
                                     ma_dv=ma_dv,
                                     ma_ktv=ma_ktv,
                                     email=email)
            msg = 'Đặt lịch thành công!'
        except Exception as ex:
            db.session.rollback()
            err_msg = str(ex)

    ds_dich_vu = dao.load_all_services()
    ds_ktv = dao.load_staff()
    return render_template('booking.html',
                           services=ds_dich_vu,
                           staff=ds_ktv,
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
    msg = None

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
