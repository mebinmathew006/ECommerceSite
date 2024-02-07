
from flask import Blueprint,render_template,request,redirect,url_for,flash,session
from database import * 
admin=Blueprint('admin',__name__)

@admin.route("/admin_home")
def admin_home():
    return render_template("admin_home.html")

@admin.route('/admin_man_category',methods=['get','post'])
def admin_man_category():
    data={}
    qry="SELECT * FROM product_category"
    det=select(qry)
    data['all']=det
    if 'action' in request.args:
        action=request.args['action']
        category_id=request.args['category_id']
    else:
        action=None
    if action=="update":
        qry="select * from product_category where category_id='%s'"%(category_id)
        det=select(qry) 
        data['up']=det
        
    if 'category_upd' in request.form:
        category=request.form['category']
        
        qry="update product_category set category_name='%s' where category_id='%s'"%(category,category_id)
        update(qry)
        flash('Updated Successfully')
        return redirect(url_for('admin.admin_man_category'))
        
    if action=="delete":
       qry="delete from product_category where category_id='%s'"%(category_id) 
       flash('Deleted Successfully')
       delete(qry)  
       return redirect(url_for('admin.admin_man_category'))
    if 'category_add' in request.form:
        categor=request.form['category1']
        qry="insert into product_category values (null,'%s')"%(categor)
        insert(qry)
        flash('Added Successfully')
        return redirect(url_for('admin.admin_man_category'))
    return render_template("admin_man_category.html",data=data) 


@admin.route('/admin_view_shops',methods=['get','post'])
def admin_view_shops():
    data={}
    qry="SELECT * FROM `shops`"
    det=select(qry)
    data['all']=det
    if 'action' in request.args:
        action=request.args['action']
        shop_id=request.args['shop_id']
        l_id=request.args['l_id']
    else:
        action=None
    if action=="accept":
        
        qry="update login set user_type='shop' where login_id='%s'"%(l_id)
        update(qry)
        qry="update shops set status='Verified' where shop_id='%s'"%(shop_id)
        update(qry)
        flash('Accepted Successfully')
        return redirect(url_for('admin.admin_view_shops'))
        
    if action=="reject":
     
      qry="update login set user_type='not_verified' where login_id='%s'"%(l_id)
      update(qry)
      qry="update shops set status='Unverified' where shop_id='%s'"%(shop_id)
      update(qry)
      flash('Rejected Successfully')
      return redirect(url_for('admin.admin_view_shops'))

    return render_template("admin_view_shops.html",data=data)  

@admin.route('/admin_view_product',methods=['get','post'])
def admin_view_product():
    data={}
    qry="SELECT * FROM `products` INNER JOIN `product_category` USING(`category_id`) INNER JOIN `shops` USING(`shop_id`) "
    det=select(qry)
    data['all']=det
    return render_template("admin_view_products.html",data=data) 

@admin.route('/admin_view_stock',methods=['get','post'])
def admin_view_stock():
    data={}
    qry="SELECT * FROM `stocks` INNER JOIN `products` USING (`product_id`)"
    det=select(qry)
    data['all']=det
    return render_template("admin_view_stock.html",data=data)    


@admin.route('/admin_view_compliant',methods=['get','post'])
def admin_view_compliant():
    data={}
    qry="SELECT * FROM `complaints` INNER JOIN `users` USING(`user_id`)"
    det=select(qry)
    data['all']=det

    if 'action' in request.args:
        action=request.args['action']
        
    else:
        action=None

    if action=="replay":
       data['up']=0
       session['comp_id']=comp_id=request.args['c_id']
    if "sub_replay" in request.form:
        replay=request.form['replay']
        qry="UPDATE `complaints` SET `reply`='%s' WHERE `complaint_id`='%s'"%(replay,session['comp_id'])
        update(qry)
        flash("Replied")
        return redirect(url_for('admin.admin_view_compliant'))    
    return render_template("admin_view_compliants.html",data=data)     
   
@admin.route('/admin_view_users',methods=['get','post'])
def admin_view_users ():
    data={}
    qry="SELECT * FROM users"
    det=select(qry)
    data['all']=det 
       
    return render_template("admin_view_users.html",data=data)
