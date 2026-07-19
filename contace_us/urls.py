from django.urls import path
from . import views

urlpatterns = [
    path('contact/' , views.Contact_Person.as_view() , name = "contact_us"),

]
