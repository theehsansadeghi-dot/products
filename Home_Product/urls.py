from django.urls import path
from . import views


urlpatterns = [
    path('' , views.Home_Product_Page.as_view() , name="home_site"),
]
