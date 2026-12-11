
from flask import Flask, render_template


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







if __name__ == "__main__":
    app.run(debug=True)