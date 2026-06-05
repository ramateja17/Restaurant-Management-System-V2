from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),
    path('adminlogin/', views.adminlogin, name='adminlogin'),
    path('userlogin/', views.userlogin, name='userlogin'),
    path('adminregister/', views.adminregister, name='adminregister'),
    path('admindashboard/', views.admindashboard, name='admindashboard'),
    path('addmenu/', views.addmenu, name='addmenu'),
    path('viewmenu/', views.viewmenu, name='viewmenu'),
    path('managemenu/',views.managemenu, name='managemenu'),
    path('deletemenu/<int:id>/', views.deletemenu, name='deletemenu'),
    path('updatemenu/<int:id>/', views.updatemenu, name='updatemenu'),
    path('userlogin/', views.userlogin, name='userlogin'),
    path('userdashboard/', views.userdashboard, name='userdashboard'),
    path('userlogout/', views.userlogout, name='userlogout'),
    path('userviewmenu/',views.userviewmenu, name='userviewmenu'),
    path('addtocart/<int:menu_id>/', views.addtocart, name='addtocart'),
    path('viewcart/', views.viewcart, name='viewcart'),
    path('modifycart/', views.modifycart, name='modifycart'),
    path('deletecart/<int:cart_id>/', views.deletecart, name='deletecart'),
    path('viewbill',views.viewbill, name='viewbill'),
    path('generatebill/', views.generatebill, name='generatebill'),
    path('vieworders/',views.vieworders,name='vieworders'),
    path('dailyprofit/', views.dailyprofit, name='dailyprofit'),
]