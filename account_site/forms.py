from django import forms
from .models import User
from django.core.exceptions import ValidationError

class Rigster_Page_Form(forms.Form):
    email = forms.EmailField(label='ایمیل' ,widget=forms.EmailInput(attrs={
        'class' : 'type_account',
        'placeholder':'ایمیل خود را وارد کنید'
    }))
    
    password = forms.CharField(label='رمز عبور' ,widget=forms.PasswordInput(attrs={
        'class' : 'type_account',
        'placeholder':'رمز عبور خود را وارد کنید'
    }))
        
    confirm_password = forms.CharField(label='تکرار رمز عبور' ,widget=forms.PasswordInput(attrs={
        'class' : 'type_account',
        'placeholder':'تکرار رمز عبور خود را وارد کنید'
    }))


    def pass_confirm_data(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')
        
        if password == confirm_password:
            return confirm_password
        else:
            raise ValidationError('رمز عبور باید با هم برابر باشد')
        
        
        
class Login_Page_Form(forms.Form):
    email = forms.EmailField(label='ایمیل' ,widget=forms.EmailInput(attrs={
        'class' : 'type_account',
        'placeholder':'ایمیل خود را وارد کنید'
    }))
    
    password = forms.CharField(label='رمز عبور' ,widget=forms.PasswordInput(attrs={
        'class' : 'type_account',
        'placeholder':'رمز عبور خود را وارد کنید'
    }))
    
    
# class Forget_Pass_Page(forms.Form):
#     email = forms.EmailField(label='ایمیل' ,widget=forms.EmailInput(attrs={
#         'class' : 'type_account',
#         'placeholder':'ایمیل خود را وارد کنید'
#     }))
    
#     password = forms.CharField(label='رمز عبور' ,widget=forms.PasswordInput(attrs={
#         'class' : 'type_account',
#         'placeholder':'رمز عبور خود را وارد کنید'
#     }))
        
#     confirm_password = forms.CharField(label='تکرار رمز عبور' ,widget=forms.PasswordInput(attrs={
#         'class' : 'type_account',
#         'placeholder':'تکرار رمز عبور خود را وارد کنید'
#     }))


#     def pass_confirm_data(self):
#         password = self.cleaned_data.get('password')
#         confirm_password = self.cleaned_data.get('confirm_password')
        
#         if password == confirm_password:
#             return confirm_password
#         else:
#             raise ValidationError('رمز عبور باید با هم برابر باشد')
        
        
        
class Check_Email(forms.Form):
    email = forms.EmailField(label='email',widget=forms.EmailInput(attrs={
            'class':'type_account',
            'placeholder':'ایمیل خود را وارد کنید'
                             }))
        
    
class Check_Password(forms.Form):
    password = forms.CharField(label='رمز عبور' ,widget=forms.PasswordInput(attrs={
        'class' : 'type_account',
        'placeholder':'کد ارسال شده را وارد کنید'
    }))
    
    
    
class Change_Passwod(forms.Form):
    password = forms.CharField(label='رمز عبور' ,widget=forms.PasswordInput(attrs={
        'class' : 'type_account',
        'placeholder':'رمز عبور خود را وارد کنید'
    }))
        
    confirm_password = forms.CharField(label='تکرار رمز عبور' ,widget=forms.PasswordInput(attrs={
        'class' : 'type_account',
        'placeholder':'تکرار رمز عبور خود را وارد کنید'
    }))
    
    def pass_confirm_data(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')
        
        if password == confirm_password:
          return confirm_password
        else:
             raise ValidationError('رمز عبور باید با هم برابر باشد')
         
class Active_Account_Form(forms.Form):
        active_account_user = forms.CharField(label='فعال کردن حساب کاربری' ,widget=forms.PasswordInput(attrs={
        'class' : 'type_account',
        'placeholder':'کد فعال سازی حساب کاربری خود را وارد کنید'
    }))