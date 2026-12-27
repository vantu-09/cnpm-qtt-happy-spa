from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import cloudinary
from urllib.parse import quote_plus


app = Flask(__name__)
app.secret_key = 'JKHGIUGYUF(*&^&*^*YTTDYFJHGH*T^&T*T&GHKJHJGH'
password = quote_plus("abc0321@")
app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://34FDEMQV8saMYsg.root:0oSfjJamZEFOwkCy@gateway01.ap-southeast-1.prod.aws.tidbcloud.com:4000/happyspa?charset=utf8mb4"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = True
app.config['PAGE_SIZE'] = 4

db = SQLAlchemy(app=app)
login = LoginManager(app=app)
login.login_view = 'login_view'
login.login_message = 'Vui lòng đăng nhập để tiếp tục'
login.login_message_category = 'warning'

cloudinary.config(
    cloud_name='dxxwcby8l',
    api_key='792844686918347',
    api_secret='T8ys_Z9zaKSqmKWa4K1RY6DXUJg'
)


