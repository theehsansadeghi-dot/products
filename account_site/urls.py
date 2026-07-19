from django.urls import path
from . import views

urlpatterns = [
    path('rigster/', views.Rigster_Form.as_view() , name="rigster_form"),
    path('login/', views.Login_Form_Data.as_view() , name="login_form"),
    path('forget-pass/', views.Check_EmailView.as_view() , name="forget_password"),
    path('code-check/', views.Check_CodeView.as_view() , name="check_code"),
    path('change-pass/', views.ChangePassword_View.as_view() , name="change_pass"),
    path('active/', views.Active_Account.as_view() , name="active_form"),
    path('logout/' , views.Logout_Page.as_view() , name = "logout_page"),
]
