from django.urls import path
from . import views

urlpatterns = [
    path('product/' , views.Product_List_All.as_view() , name='product_list'),
    path('cat/<str:cat>' , views.Product_List_All.as_view() , name='product_category'),
    path('brand/<str:brand>' , views.Product_List_All.as_view() , name='product_brand'),
    path('product-detail/<str:title>' , views.Product_Detail.as_view() , name='product_detail')   ,
    path('add_to_cart/<int:product_id>/',views.add_to_cart , name = "add_to_cart"),
    path('cart/',views.cart_page , name = "cart_page"),
    path('remove-cart/<str:product_id>/',views.remove_cart_user , name = "remove_cart"),
]