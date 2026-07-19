from django.db import models
from django.utils.translation import gettext_lazy as _
# Create your models here.

class Person_Contact(models.Model):
    full_name = models.CharField(verbose_name=_("نام و نام خانوادگی"), max_length=150)
    email = models.EmailField(verbose_name=_("ایمیل"), max_length=150) 
    text_person = models.TextField()
    
    def __str__(self):
        return self.full_name
    
    
    class Meta:
        verbose_name = 'نظر'
        verbose_name_plural = 'نظرات' 
     
     
class Adress_Site(models.Model):
    name = models.CharField(verbose_name=_("نام سایت"), max_length=150)
    adress = models.CharField(verbose_name=_("ادرس"), max_length=150)
    number_site = models.CharField(verbose_name=_("شماره سایت"), max_length=150)
    email = models.EmailField(verbose_name=_("ایمیل سایت"), max_length=254)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'سایت'
        verbose_name_plural = 'مشخصات سایت'