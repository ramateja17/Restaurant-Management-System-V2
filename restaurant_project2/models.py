from django.db import models


class Admin(models.Model):
    admin_id = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.admin_id


class Menu(models.Model):
    item_name = models.CharField(max_length=100)
    price = models.IntegerField()
    category = models.CharField(max_length=100)
    image = models.ImageField(upload_to='menu_images/')

    def __str__(self):
        return self.item_name


class Customer(models.Model):
    customer_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return self.customer_name
    


class Cart(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    menu_item = models.ForeignKey(Menu, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

    def total_price(self):
        return self.menu_item.price * self.quantity
    

class Orders(models.Model):

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE
    )

    total_amount = models.FloatField()

    order_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return str(self.id)