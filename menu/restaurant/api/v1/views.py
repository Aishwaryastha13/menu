from rest_framework.generics import (RetrieveUpdateDestroyAPIView, ListAPIView, 
                                     CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView)
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from menu.restaurant.models import Menu, Category
from menu.restaurant.api.v1.serializers import MenuSerializer

class MenuListAPIView(ListAPIView):
    serializer_class = MenuSerializer
    feature_flag = "Restaurant"
    filter_backends = [DjangoFilterBackend, SearchFilter]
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
