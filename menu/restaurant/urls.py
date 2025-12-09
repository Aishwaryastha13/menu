from django.urls import path
from menu.restaurant.api.v1.views import MenuListAPIView

app_name = "menu"
urlpatterns = [
    
    path("", MenuListAPIView.as_view(), name="restaurants"),
#     path("restaurant-create/", RestaurantCreateAPIView.as_view(), name="restaurant-create"),
#     path("restaurant/<slug:slug>", RestaurantRetriveUpdateDestroyAPIView.as_view(), name="restaurant")

]