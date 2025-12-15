from rest_framework.generics import (RetrieveUpdateDestroyAPIView, ListAPIView, 
                                     CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView)
from rest_framework.filters import SearchFilter
from menu.restaurant.models import Menu
from menu.restaurant.api.v1.serializers import MenuSerializer

class MenuListAPIView(ListAPIView):
    serializer_class = MenuSerializer
    feature_flag = "Restaurant"
    filterset_fields = ["name"]
    search_fields = ["name"]
    
    def get_queryset(self):
        return Menu.objects.all()
    
# class RestaurantCreateAPIView(CreateAPIView):
#     queryset = Restaurant.objects.all()
#     serializer_class = RestaurantSerializer


# class RestaurantRetriveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
#     queryset = Restaurant.objects.all()
#     serializer_class = RestaurantSerializer
#     lookup_field = 'slug'
