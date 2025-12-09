from django.db import models
from django.conf import settings
from menu.core.models import BaseModel

class Customer(BaseModel):
    # user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    cus_name = models.CharField(max_length=100)
    address = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    
    def __str__(self):
        return self.name
    
class Category(BaseModel):
    name = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name
    

class Menu(BaseModel):
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    is_available = models.BooleanField(default=True)
    image = models.ImageField(upload_to='menu_images/', blank=True, null=True)
    
    def __str__(self):
        return self.name
    
ORDER_TYPE_CHOICES = [('dine_in', 'Dine_In'), 
                      ('takeaway', 'Take Away'), 
                      ('delivery', 'Delivery'),]

PAYMENT_METHOD = [('cash', 'Cash'),
                  ('card', 'Card'),
                  ('online_payment', 'Online Payment'),]

class Order(BaseModel):
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=50)
    customer_phone = models.CharField(max_length=20, blank=True, null=True)
    customer_email = models.CharField(blank=True, null=True)
    table_number = models.CharField(max_length=10, blank=True, null=True)
    order_type = models.CharField(max_length=20, choices= ORDER_TYPE_CHOICES, default= 'dine_in')
    order_quantity = models.PositiveIntegerField(default=1)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    payment_method = models.CharField(max_length=20, choices= PAYMENT_METHOD, default= 'cash')


    def subtotal(self):
        return self.menu.price * self.order_quantity


    def __str__(self):
        # order.total_amount = menu.price
        # order.save()
        return f"{self.id} - {self.customer_name} = {self.subtotal()}"
    
    # @property
    # def calculate_total(self):
    #     return sum(item.subtotal) for item in self.items.all()

    # def save(self, *args, **kwargs):
    #     super().save(*args, **kwargs)
    #     self.total_amount = self.calcualte_total


# class OrderItem(BaseModel):
#     order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
#     menu = models.ForeignKey(Menu, on_delete=models.CASCADE)
#     quantity = models.PositiveIntegerField(default=1)

#     def subtotal(self):
#         return self.menu.price * self.quantity
