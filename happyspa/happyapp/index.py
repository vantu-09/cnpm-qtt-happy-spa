import math
from flask import render_template, request, redirect
from flask_login import login_user, logout_user, login_required
from happyapp import app, dao, login



# --------------------Nguyễn Văn Tú-----------------#
@app.route("/")
@login_required
def index():
    products = dao.load_products(
        kw=request.args.get('kw'),
        cate_id=request.args.get('category_id'),
        page=int(request.args.get('page', 1))
    )
    page_size = app.config['PAGE_SIZE']
    return render_template(
        'index.html',
        products=products,
        pages=math.ceil(dao.count_products() / page_size)
    )


@app.route('/login')
def login_view():
    return render_template('login.html')

@app.route('/login', methods=['post'])
def login_process():
    username = request.form.get('username')
    password = request.form.get('password')
    remember = bool(request.form.get('remember'))

    u = dao.authenticate(username=username, password=password)
    print("DEBUG LOGIN:", username, "=> USER:", u)

    if u:
        login_user(user=u, remember=remember)
        next_url = request.args.get('next')
        return redirect(next_url if next_url else '/')

    return render_template('login.html', err_msg='Số điện thoại hoặc mật khẩu không đúng!')


@app.route('/logout')
def logout_view():
    logout_user()
    return redirect('/login')


@login.user_loader
def load_user(user_id):
    return dao.get_user_by_id(int(user_id))


# -----------------------Võ Trọng Tú----------------------#

@app.route('/report')
def report_view():
    return render_template('report.html')

@app.route('/receipt_service')
def receipt_service_view():
    return render_template('receipt_service.html')

@app.route('/invoice')
def invoice_view():
    return render_template('invoice.html')

@app.route('/payment')
def payment_view():
    return render_template('payment.html')


# -----------------------Trần Anh Quốc-----------------#
@app.route('/services')
def services():
    return render_template('services.html')