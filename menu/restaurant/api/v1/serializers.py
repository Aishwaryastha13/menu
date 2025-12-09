from rest_framework import serializers
from menu.restaurant.models import Menu, Category, Order

class MenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Menu
        fields = ['id', 'user', 'name', 'address', 'phone']
        read_only_fields = ['id', 'slug']


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']
        read_only_fields = ['id', 'slug']


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['id', 'customer_name', 'customer_phone', 'customer_email', 'table_number', 'order_type' , 'total_amount', 'payment_method']
        read_only_fields = ['id', 'slug']


    


