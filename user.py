from datetime import datetime

from flask import (Blueprint, flash, redirect, render_template, request,
                   session, url_for)
from database import *

user=Blueprint('user',__name__)


@user.route("/user_home")
def user_home():
    return render_template('user_home.html')

@user.route('/user_view_shops',methods=['get','post'])
def user_view_shops():
    data={}
    qry="SELECT * FROM `shops`"
    det=select(qry)
    data['all']=det
    return render_template("user_view_shops.html",data=data)

@user.route('/user_view_products',methods=['get','post'])
def user_view_products():
    data={}
    qry="select * from product_category"
    det=select(qry)
    data['cat']=det
    qry="SELECT * FROM `products` INNER JOIN `product_category` USING(`category_id`) INNER JOIN `shops` USING(`shop_id`) INNER JOIN `stocks` USING(`product_id`)"
    det=select(qry)
    data['all']=det
    if 'sub_search' in request.form: 
        search=request.form['search']+'%'
        qry="SELECT * FROM `products` INNER JOIN `product_category` USING(`category_id`) INNER JOIN `shops` USING(`shop_id`) INNER JOIN `stocks` USING(`product_id`) WHERE `product_name` LIKE '%s'"%(search)
        det=select(qry)
        data['all']=det
    if 'sub_cat' in request.form:
        category=request.form['cat']
        qry="SELECT * FROM `products` INNER JOIN `product_category` USING(`category_id`) INNER JOIN `shops` USING(`shop_id`) INNER JOIN `stocks` USING(`product_id`) WHERE `category_id`='%s'"%(category)
        det=select(qry)
        data['all']=det
    return render_template("user_view_products.html",data=data) 
 
@user.route('/user_order_product',methods=['get','post'])
def user_order_product():
    data={}
    session['pro_id']=pro_id=request.args['pid']
    qry="SELECT * FROM `products` INNER JOIN `product_category` USING(`category_id`) INNER JOIN `shops` USING(`shop_id`) INNER JOIN `stocks` USING(`product_id`) where product_id='%s'"%(pro_id)
    data['all']=select(qry)
    if "sub_order" in request.form:
        quan=request.form['quan']
        shid=request.form['sid']
        price=request.form['price']
        amot=int(quan)*int(price)
        if quan=='0':
            flash('Select a quantity')
        else:
           qry="SELECT * FROM `order_master` WHERE (user_id='%s' AND `status`='pending')"%(session['uid'])
           det=select(qry)
           if det:
                or_id=det[0]['order_master_id']
                qry="select * from order_details where product_id='%s' and order_master_id='%s'"%(session['pro_id'],or_id)
                det=select(qry)
                if det:
                    
                    qry="update order_details set quantity=quantity+'%s',amount=amount+'%s' where product_id='%s' and order_master_id='%s'"%(quan,amot,session['pro_id'],or_id)
                    update(qry)
                else:    
                    qry="INSERT INTO `order_details` VALUES(NULL,'%s','%s','%s','%s')"%(or_id,session['pro_id'],quan,amot)
                    insert(qry)
           else:    
               qry="INSERT INTO `order_master` VALUES(NULL,'%s','%s',NOW(),NULL,'pending')"%(session['uid'],shid) 
               or_id=insert(qry)
               qry="INSERT INTO `order_details` VALUES(NULL,'%s','%s','%s','%s')"%(or_id,session['pro_id'],quan,amot)
               insert(qry)
          
    return render_template('user_view_item.html',data=data)
   
@user.route('/user_view_cart',methods=['get','post'])
def user_view_cart():
    data={}
    qry="SELECT * FROM `order_details` INNER JOIN `order_master` USING(`order_master_id`)  INNER JOIN `products` USING(`product_id`) WHERE (`order_master`.`status`='pending') AND `order_master`.user_id='%s'"%(session['uid'])
    det=select(qry)
    amnt=0
    for i in det:
        amnt=int(amnt)+int(i['amount'])
    session['total']=data['total']=amnt
    data['all']=det  
    if 'action' in request.args:
        action=request.args['action']
        om_id=request.args['om_id']
    else:
        action=None
    if action=='buy':  
        data['check']=0
    if 'pay' in request.form:    
        if det:
            for i in det:
                qry="update stocks set quantity=quantity- '%s' where product_id='%s'" %(i['quantity'],i['product_id'])
                update(qry)

        qry="update order_master set `status`='paid',total='%s' where order_master_id='%s'"%(amnt,om_id)
        update(qry)
        flash('Payment is Successful') 
        return redirect(url_for('user.user_view_cart')) 
    return render_template("user_view_cart.html",data=data)   
 
@user.route('/user_view_order',methods=['get','post'])
def user_view_order():
    data={}
    qry="SELECT * FROM `order_details` INNER JOIN `order_master` USING(`order_master_id`)  INNER JOIN `products` USING(`product_id`) WHERE (`order_master`.`status`='paid') AND `order_master`.user_id='%s'"%(session['uid'])
    det=select(qry)
    data['all']=det  
    return render_template("user_view_order.html",data=data)    
 

 
@user.route('/user_view_history',methods=['get','post'])
def user_view_history():
    data={}
    qry="SELECT * FROM `order_details` INNER JOIN `order_master` USING(`order_master_id`)  INNER JOIN `products` USING(`product_id`) WHERE (`order_master`.`status`='delivered' or `order_master`.`status`='reviewed') AND `order_master`.user_id='%s'"%(session['uid'])
    det=select(qry)
    data['all']=det  
    if 'action' in request.args:
        action=request.args['action']
        pro_id=request.args['pid']
        session['om_id']=omid=request.args['omid']
    else:
        action=None
    if action=='rate':  
        data['check']=0
    if 'sub_review' in request.form:
        rate= request.form['rate']
        review= request.form['feed']
        qry="insert into ratings values(null,'%s','%s','%s','%s',now())"%(session['uid'],pro_id,rate,review)
        insert(qry)
        qry="update order_master set `status`='reviewed' where order_master_id='%s'"%(omid)
        update(qry)
        flash('Thanks For the Review')
        return redirect(url_for('user.user_view_history'))    
    return render_template("user_view_history.html",data=data)    

@user.route('/user_send_compliant',methods=['get','post'])
def user_send_compliant():
    data={}
    qry="SELECT * FROM `complaints` INNER JOIN `users` USING(`user_id`) where user_id='%s'"%(session['uid'])
    det=select(qry)
    data['all']=det
    if "sub_comp" in request.form:
        comp=request.form['comp']
        qry="INSERT INTO `complaints` VALUES(NULL,'%s','%s','pending',NOW())"%(session['uid'],comp)
        insert(qry)
        flash("Compliant Registered")
        return redirect(url_for('user.user_send_compliant'))    
    return render_template("user_send_compliant.html",data=data)    