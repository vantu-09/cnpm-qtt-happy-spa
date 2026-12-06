from flask import Flask, render_template

app = Flask(
    __name__,
    template_folder="happyapp/templates",
    static_folder="happyapp/static"
)

@app.route("/")
@app.route("/login", methods=["GET", "POST"])
def login():
    return render_template("login.html")


#
@app.route('/report')
def report():
    return render_template("report.html")

@app.route('/receipt_service')
def receipt_service():
    return render_template("receipt_service.html")

@app.route('/invoice')
def invoice_view():
    return render_template('invoice.html')

if __name__ == "__main__":
    app.run(debug=True)