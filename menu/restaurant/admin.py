from django.contrib import admin
from menu.restaurant.models import Menu, Category, Order


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'image')
    search_fields = ('name', 'description')
    list_filter = ('name', 'description')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'customer_phone', 'customer_email', 'table_number', 'order_type' , 'total_amount', 'payment_method')
    search_fields = ('customer_name', 'customer_phone', 'customer_email', 'table_number')
    list_filter = ('customer_name', 'customer_phone', 'customer_email', 'table_number')
