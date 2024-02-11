from flask import Blueprint,render_template,request,redirect,url_for,flash,session
from database import * 
import uuid
shop=Blueprint('shop',__name__)

@shop.route("/shop_home")
def shop_home():
    return render_template("shop_home.html")
   
@shop.route('/shop_man_products',methods=['get','post'])
def shop_man_products():
    data={}
    
    qry="SELECT * FROM products INNER JOIN `product_category` USING (`category_id`) WHERE shop_id='%s'"%(session['shop_id'])
    deta=select(qry)
    data['all']=deta
    qry="select * from product_category"
    det=select(qry)
    data['category']=det
    if 'action' in request.args:
        action=request.args['action']
        pro_id=request.args['p_id']
    else:
        action=None
    if action=="update":
        qry="SELECT * FROM products INNER JOIN `product_category` USING (`category_id`) WHERE product_id='%s'"%(pro_id)
        det=select(qry) 
        data['up']=det
        
    if 'upd_pro' in request.form:
        category=request.form['category']
        pname=request.form['pname']
        rate=request.form['price']
        details=request.form['details']
        img=request.files['img']
        path='static/'+str(uuid.uuid4())+img.filename
        img.save(path)
        qry="UPDATE `products` SET `category_id`='%s',`shop_id`='%s',`product_name`='%s',`details`='%s',`price`='%s',`image`='%s' WHERE `product_id`='%s'"%(category,session['shop_id'],pname,details,rate,path,pro_id)
        update(qry)
        flash('Updated Successfully')
        return redirect(url_for('shop.shop_man_products'))
        
    if action=="delete":
       qry="delete from products where product_id='%s'"%(pro_id) 
       delete(qry)
       qry="delete from stocks where product_id='%s'"%(pro_id) 
       delete(qry)
       flash('Deleted Successfully')
       return redirect(url_for('shop.shop_man_products'))
    if 'add_pro' in request.form:
       
        category=request.form['category']
        pname=request.form['product_name']
        rate=request.form['price']
        details=request.form['details']
        img=request.files['img']
        path='static/'+str(uuid.uuid4())+img.filename
        img.save(path)
        qry="INSERT INTO `products` VALUES(NULL,'%s','%s','%s','%s','%s','%s')"%(category,session['shop_id'],pname,details,rate,path)
        pid=insert(qry)
        qry="INSERT INTO `stocks` VALUES (NULL,'%s',0,NOW())"%(pid)
        insert(qry)
        flash('Added Successfully')
        return redirect(url_for('shop.shop_man_products'))
    return render_template("shop_man_products.html",data=data)  
@shop.route('/shop_view_category',methods=['get','post'])
def shop_view_category():        
    data={} 
    qry="SELECT * FROM  product_category"
    det=select(qry) 
    data['cat']=det
    return render_template("shop_view_category.html",data=data) 

@shop.route('/shop_view_rating',methods=['get','post'])
def shop_view_rating():        
    data={} 
    qry="SELECT * FROM `ratings` INNER JOIN products USING (`product_id`) INNER JOIN users USING (`user_id`) WHERE shop_id='%s'"%(session['shop_id'])
    det=select(qry) 
    data['all']=det
    return render_template("shop_view_rating.html",data=data)  

@shop.route('/shop_view_orders',methods=['get','post'])
def shop_view_orders():        
    data={} 
    qry="SELECT * FROM `order_details` INNER JOIN `order_master` USING (`order_master_id`) INNER JOIN `products` USING (`product_id`) INNER JOIN `users` USING (`user_id`) WHERE (`products`.shop_id='%s') and (order_master.status!='Rejected') "%(session['shop_id'])
    det=select(qry) 
    data['all']=det
    if 'action' in request.args:
        action=request.args['action']
        aid=request.args['id']
    else:
        action=None
    if action=="reject":
        qry="UPDATE `order_master` SET `status`='Rejected' WHERE `order_master_id`='%s'"%(aid)
        update(qry)
        flash("Rejected Successfully")
        return redirect(url_for('shop.shop_view_orders'))
    if action=="accept":
        qry="UPDATE `order_master` SET `status`='Accepted' WHERE `order_master_id`='%s'"%(aid)
        update(qry)
        flash("Accepted Successfully")  
        return redirect(url_for('shop.shop_view_orders'))
    if action=="payment":
        qry="select * from payment where order_master_id='%s'"%(aid)  
        det=select(qry) 
        data['pay']=det   
    if action=="deliver":
        qry="UPDATE `order_master` SET `status`='Delivered' WHERE `order_master_id`='%s'"%(aid)
        update(qry)
        flash("Delivered Successfully") 
        return redirect(url_for('shop.shop_view_orders'))
    if action=="customer":
        qry="select * from users where user_id='%s'"%(aid)  
        det=select(qry) 
        data['user']=det      
    return render_template("shop_view_orders.html",data=data)  


@shop.route('/shop_update_stock',methods=['get','post'])
def shop_update_stock():
    data={}
    
    qry="SELECT * FROM `stocks` INNER JOIN `products` USING(`product_id`) WHERE `shop_id`='%s'"%(session['shop_id'])
    deta=select(qry)
    data['all']=deta
    if 'action' in request.args:
        action=request.args['action']
        st_id=request.args['st_id']
    else:
        action=None
    if action=="update":
        data['up']=0
        
    if 'upd_stock' in request.form:
        stock=request.form['stock']
        qry="UPDATE `stocks` SET `quantity`='%s',date_time=now() WHERE `stock_id`='%s'"%(stock,st_id)
        update(qry)
        flash('Updated Successfully')
        return redirect(url_for('shop.shop_update_stock'))
    return render_template("shop_update_stock.html",data=data)


        
