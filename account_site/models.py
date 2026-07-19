from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    email = models.EmailField(max_length=254 , verbose_name='ایمیل')
    email_active_code = models.CharField(max_length=450 , verbose_name='کد ایمیل')
    
    class Meta :
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربران'
        
    def __str__(self):
        return self.email