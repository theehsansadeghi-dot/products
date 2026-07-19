from django.shortcuts import render , redirect
from django.urls import reverse
from .models import User
from django.views import View
from .forms import Rigster_Page_Form , Login_Page_Form , Change_Passwod , Check_Email , Check_Password , Active_Account_Form
from django.contrib.auth import login , logout
from django.http import Http404
from django.utils.crypto import get_random_string
from django.core.mail import send_mail
from django.http import HttpResponse
import random
from django.contrib import messages

# Create your views here.



class Rigster_Form(View):
    def get(self , request):
        rigster_context_data = Rigster_Page_Form()
        return render(request , 'site_account/rigster_form.html' , {'form_rigster' :rigster_context_data})
    def post(self , request):
        rigster_context_data = Rigster_Page_Form(request.POST)
        if rigster_context_data.is_valid():
            get_email = rigster_context_data.cleaned_data.get('email')
            get_password = rigster_context_data.cleaned_data.get('password')
            
            user_exists = User.objects.filter(email__iexact = get_email).first()
            
            if user_exists:
                rigster_context_data.add_error('email' ,'این ایمیل تکرای می باشد')
                
                return render(request , 'site_account/rigster_form.html' , {'form_rigster' :rigster_context_data})
            else:
                number_random =random.randint(100000,999999)
                user = User(email=get_email , username=get_email ,email_active_code=number_random)
                user.is_active = False
                user.set_password(get_password)
                user.save()
                request.session['active_account'] = user.email_active_code
                request.session['active_email_user']=user.email
                send_mail(
                    subject="سلام",
                    message=f" کد برای اکتیو کردن ایمیل {user.email_active_code}",
                    from_email=None,
                    recipient_list=[user.email],
                    fail_silently=False
                )
                
                return redirect(reverse('active_form'))
        return render(request , 'site_account/rigster_form.html' , {'form_rigster' :rigster_context_data})
        
                


class Active_Account(View):
    def get(self, request):
        form = Active_Account_Form()
        return render(request, 'site_account/active_account.html', {'form': form})

    def post(self, request):
        form = Active_Account_Form(request.POST)
        
        if form.is_valid():
            # فرض می‌کنیم فیلد فرم شما نامش 'active_code' یا چیزی شبیه به این است که کاربر کد را وارد کند
            user_input_code = form.cleaned_data.get('active_account_user') 
            
            # دریافت مقادیر از سشن
            session_code = request.session.get('active_account')
            session_email = request.session.get('active_email_user')
            
            # ۱. چک کردن اینکه آیا اصلاً سشنی وجود دارد یا خیر
            if not session_code or not session_email:
                form.add_error('active_account_user', 'جلسه شما منقضی شده یا ثبت نام انجام نشده است.')
                return render(request, 'site_account/active_account.html', {'form': form})

            # ۲. تبدیل هر دو به String برای مقایسه دقیق و جلوگیری از خطا
            if str(user_input_code) == str(session_code):
                user = User.objects.filter(email__iexact=session_email).first()
                
                if user:
                    user.is_active = True
                    user.save()
                    
                    # پاک کردن سشن‌ها بعد از موفقیت
                    del request.session['active_account']
                    del request.session['active_email_user']
                    
                    return redirect('login_form')
                else:
                    form.add_error('active_account_user', 'کاربری یافت نشد.')
            else:
                form.add_error('active_account_user', 'کد وارد شده اشتباه است.')
                
        return render(request, 'site_account/active_account.html', {'form': form})

        
class Check_EmailView(View):
    def get(self , request):
        form = Check_Email()
        return render(request , 'site_account/checkemail.html' , {'form':form})
    def post(self , request):
        form = Check_Email(request.POST)
        
        if form.is_valid():
            email = form.cleaned_data.get('email')
            user = User.objects.filter(email__iexact=email).first()
            
            if user:
                number_random =random.randint(100000,999999)
                
                request.session['rest_email'] = email
                request.session['number_random'] = number_random
                
                
                send_mail(
                    subject="سلام",
                    message=f"کد فراموشی رمز عبور : {number_random}",
                    from_email=None,
                    recipient_list=[user.email],
                    fail_silently=False
                    )
                return redirect('check_code')
            else:
                form.add_error('email','ایمیل وارد کرده اشتباه می باشد')
        return render(request , 'site_account/checkemail.html' , {'form':form})
        
class Check_CodeView(View):
    def get(self , request):
        if 'rest_email' not in request.session:
            return redirect('forget_password')
        form = Check_Password()
        return render(request , 'site_account/checkcode.html' , {'form':form})
    def post(self , request):
        form = Check_Password(request.POST)
        if form.is_valid():
            
            get_pass_user = form.cleaned_data.get('password')
            code_user = request.session.get('number_random')
            
            if str(get_pass_user) == str(code_user):
                return redirect('change_pass')
            else:
                form.add_error('password','کد وارد شده اشتباه می باشد')
        return render(request , 'site_account/checkcode.html' , {'form':form})

class ChangePassword_View(View):
    def get(self , request):
        if 'rest_email' not in request.session:
            return redirect('forget_password')
        form = Change_Passwod()
        return render(request , 'site_account/change_password.html',{'form':form})
    def post(self , request):
        form = Change_Passwod(request.POST)
        if form.is_valid():
            email = request.session.get('rest_email')
            new_password = form.cleaned_data.get('confirm_password')
            
            user = User.objects.get(email=email)
            user.set_password(new_password)
            user.save()
            
            del request.session['rest_email']
            del request.session['number_random']
            
            messages.success(request , 'رمز عبور با موفقیت تغییر یافت')
            return redirect('login_form')
            
        return render(request , 'site_account/change_password.html',{'form':form})
    

class Logout_Page(View):
     def get(self,request):
         logout(request)
         return redirect(reverse('login_form'))
     
     
     
class Login_Form_Data(View):
    def get(self, request):
        login_form = Login_Page_Form()
        return render(request , 'site_account/login_form.html' , {'login_form':login_form})
    
    def post(self , request):
        login_form = Login_Page_Form(request.POST)
        if login_form.is_valid():
            user_email = login_form.cleaned_data.get('email')
            user_password = login_form.cleaned_data.get('password')
            
            user_exists = User.objects.filter(email__iexact = user_email).first()
            
            if user_exists:
                if not user_exists.is_active:
                    login_form.add_error('email' , 'ایمیل شما فعال نشده ')
                    return render(request , 'site_account/login_form.html' , {'login_form':login_form})
                    
                password_is_confirm = user_exists.check_password(user_password)
                if password_is_confirm:
                    login(request , user_exists)
                    return redirect(reverse('home_site'))
                else:
                    login_form.add_error(None , 'نام یا ایمیل شما اشتباه می باشد')

        return render(request , 'site_account/login_form.html' , {'login_form':login_form})