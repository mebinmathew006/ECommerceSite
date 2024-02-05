from flask import Flask
from public import public
from user import user
from admin import admin
from shop import shop
app=Flask(__name__)
app.secret_key='lid' #any  variable
app.register_blueprint(user,url_prefix="/user")
app.register_blueprint(admin,url_prefix="/admin")
app.register_blueprint(shop,url_prefix="/shop")
app.register_blueprint(public)
app.run(debug=True,port=5008)
