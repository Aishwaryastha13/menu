from rest_framework.generics import (RetrieveUpdateDestroyAPIView, ListAPIView, 
                                     CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView)
from menu.restaurant.models import Menu, Category
from menu.restaurant.api.v1.serializers import MenuSerializer,OrderSerializer, CategorySerializer
   
class RestaurantListAPIView(ListAPIView):
    serializer_class = MenuSerializer
    feature_flag = "Restaurant"
    filterset_fields = ["name"]
    search_fields = ["name"]
    
    def get_queryset(self):
        return Menu.objects.all()