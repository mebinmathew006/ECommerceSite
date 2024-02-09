from flask import *
from database import *
import uuid
public=Blueprint('public',__name__)

@public.route('/')
def index():
    return render_template('index.html')
@public.route('/logout',methods=['get','post'])
def logout():   
    session.clear() 
    return redirect(url_for('public.login'))

@public.route('/login',methods=['get','post'])
def login():
    if 'login' in request.form:
        uname=request.form['uname']
        paswd=request.form['paswd']
        qry="select * from login where username='%s' and `password` ='%s' "%(uname,paswd)
        det=select(qry)      
        if det:#checking does the data of user found or not
            session['lid']=det[0]['login_id']
           
            if det[0]['user_type']=="shop":
                q="SELECT * FROM shops WHERE `login_id`='%s'"%(session['lid'])
                det=select(q)
                if det:
                    session['shop_id']=det[0]['shop_id']
                    flash('Loged in Successfully')
                return redirect(url_for("shop.shop_home"))

            elif det[0]['user_type']=="admin": 
                 flash('Loged in Successfully')
                 return redirect(url_for("admin.admin_home"))
            elif det[0]['user_type']=="user": 
                 q="SELECT * FROM `users` WHERE `login_id`='%s'"%(session['lid'])
                 ress=select(q)
                 if ress:
                    session['uid']=ress[0]['user_id']
                 flash('Loged in Successfully')
                 return redirect(url_for("user.user_home")) 
                  
        else:
            flash('Not Found')  
    return render_template('login.html')


@public.route('/user_reg',methods=['get','post'])
def reg():
    if 'signup' in request.form:
        fname=request.form['first_name']
        lname=request.form['last_name']
        place=request.form['place']
        landmark=request.form['landmark']
        phone=request.form['phone']
        email=request.form['email']
        uname=request.form['uname']
        paswd=request.form['paswd']
        hname=request.form['house_name']
        pin=request.form['pincode']
        
        
        qry="insert into login values(null,'%s','%s','user')"%(uname,paswd)
        lid=insert(qry)
        qry="insert into users values(null,'%s','%s','%s','%s','%s','%s','%s','%s','%s')"%(lid,fname,lname,hname,place,landmark,pin,phone,email)
        id=insert(qry)  
        if id:  
            flash('Registered Successfully You can login now') 
            return redirect(url_for('public.login'))
    return render_template('userreg.html')

@public.route('/shopreg',methods=['get','post'])
def shopreg():
    if 'shopup' in request.form:
        shop_name=request.form['shop_name']
        phone=request.form['phone']
        email=request.form['email']
        place=request.form['place']
        landmark=request.form['landmark']
        uname=request.form['uname']
        paswd=request.form['paswd']
        qry="insert into login values(null,'%s','%s','Unverified')"%(uname,paswd)
        lid=insert(qry)
        qry="insert into shops values(null,'%s','%s','%s','%s','%s','%s','Unverified')"%(lid,shop_name,place,landmark,phone,email)
        insert(qry)
        flash('Registered Successfully')     
    return render_template('shopreg.html')     