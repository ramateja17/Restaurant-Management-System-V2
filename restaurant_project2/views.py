from django.shortcuts import render, redirect, get_object_or_404
from .models import Admin, Menu, Customer , Cart ,Orders


def home(request):
    return render(request, 'home.html')


def adminregister(request):
    if request.method == "POST":
        admin_id = request.POST.get('admin_id')
        password = request.POST.get('password')

        if Admin.objects.filter(admin_id=admin_id).exists():
            return render(request, 'adminregister.html', {
                'error': 'Admin ID already exists'
            })

        Admin.objects.create(admin_id=admin_id, password=password)
        return redirect('adminlogin')

    return render(request, 'adminregister.html')


def adminlogin(request):
    if request.method == "POST":
        admin_id = request.POST.get('admin_id')
        password = request.POST.get('password')

        admin = Admin.objects.filter(
            admin_id=admin_id,
            password=password
        ).first()

        if admin:
            return redirect('admindashboard')

        return render(request, 'adminlogin.html', {
            'error': 'Invalid Admin ID or Password'
        })

    return render(request, 'adminlogin.html')


def admindashboard(request):
    return render(request, 'admindashboard.html')


def addmenu(request):
    if request.method == "POST":
        item_name = request.POST.get('item_name')
        price = request.POST.get('price')
        category = request.POST.get('category')
        image = request.FILES.get('image')

        Menu.objects.create(
            item_name=item_name,
            price=price,
            category=category,
            image=image
        )

        return redirect('admindashboard')

    return render(request, 'addmenu.html')


def viewmenu(request):
    menu = Menu.objects.all()
    return render(request, 'viewmenu.html', {'menu': menu})


def managemenu(request):
    menu = Menu.objects.all()
    return render(request, 'managemenu.html', {'menu': menu})


def deletemenu(request, id):
    menu = get_object_or_404(Menu, id=id)
    menu.delete()
    return redirect('managemenu')


def updatemenu(request, id):
    menu = get_object_or_404(Menu, id=id)

    if request.method == "POST":
        menu.item_name = request.POST.get('item_name')
        menu.price = request.POST.get('price')
        menu.category = request.POST.get('category')

        if request.FILES.get('image'):
            menu.image = request.FILES.get('image')

        menu.save()
        return redirect('managemenu')

    return render(request, 'updatemenu.html', {'menu': menu})



def userlogin(request):

    if request.method == "POST":

        customer_name = request.POST.get('customer_name')
        phone_number = request.POST.get('phone_number')

        customer, created = Customer.objects.get_or_create(
            phone_number=phone_number,
            defaults={'customer_name': customer_name}
        )

        request.session['customer_id'] = customer.id

        return redirect('userdashboard')

    return render(request, 'userlogin.html')


def userdashboard(request):

    return render(request, 'userdashboard.html')

def userlogout(request):

    if 'customer_id' in request.session:
        del request.session['customer_id']

    return redirect('userlogin')

def userviewmenu(request):

    menu = Menu.objects.all()

    return render(
        request,
        'userviewmenu.html',
        {'menu': menu}
    )


def addtocart(request, menu_id):

    if request.method == "POST":

        customer_id = request.session.get('customer_id')

        customer = Customer.objects.get(id=customer_id)

        menu_item = Menu.objects.get(id=menu_id)

        quantity = int(request.POST.get('quantity'))

        Cart.objects.create(
            customer=customer,
            menu_item=menu_item,
            quantity=quantity
        )

    return redirect('userviewmenu')

def viewcart(request):

    customer_id = request.session.get('customer_id')

    cart_items = Cart.objects.filter(
        customer_id=customer_id
    )

    total = 0

    for item in cart_items:
        total += item.total_price()

    return render(
        request,
        'viewcart.html',
        {
            'cart_items': cart_items,
            'total': total
        }
    )

def modifycart(request):

    customer_id = request.session.get('customer_id')

    cart_items = Cart.objects.filter(
        customer_id=customer_id
    )

    return render(
        request,
        'modifycart.html',
        {
            'cart_items': cart_items
        }
    )


def deletecart(request, cart_id):

    cart_item = Cart.objects.get(id=cart_id)

    cart_item.delete()

    return redirect('modifycart')

def viewbill(request):

    customer_id = request.session.get('customer_id')

    cart_items = Cart.objects.filter(
        customer_id=customer_id
    )

    grand_total = 0

    for item in cart_items:
        grand_total += item.total_price()

    return render(request, 'viewbill.html', {
        'cart_items': cart_items,
        'grand_total': grand_total
    }
    )

from .models import Orders

def generatebill(request):

    customer_id = request.session.get('customer_id')

    cart_items = Cart.objects.filter(
        customer_id=customer_id
    )

    grand_total = None

    if request.method == "POST":

        grand_total = 0

        for item in cart_items:
            grand_total += item.total_price()

        customer = Customer.objects.get(id=customer_id)

        Orders.objects.create(
            customer=customer,
            total_amount=grand_total
        )

    return render(
        request,
        'generatebill.html',
        {
            'cart_items': cart_items,
            'grand_total': grand_total
        }
    )



def vieworders(request):

    orders = Orders.objects.all().order_by('-id')

    return render(
        request,
        'vieworders.html',
        {
            'orders': orders
        }
    )




from django.db.models import Sum

def dailyprofit(request):

    profits = Orders.objects.values('order_date').annotate(
        total_sales=Sum('total_amount')
    )

    profit_data = []

    for item in profits:
        profit = item['total_sales'] * 10 / 100

        profit_data.append({
            'date': item['order_date'],
            'total_sales': item['total_sales'],
            'profit': profit
        })

    return render(request, 'dailyprofit.html', {
        'profit_data': profit_data
    })