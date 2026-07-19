from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _
# Create your models here.



class Product_Category(models.Model):
    title = models.CharField(verbose_name=_("عنوان"), max_length=150)
    url_title = models.CharField(verbose_name=_("ادرس عنوان"), max_length=150)
    is_active = models.BooleanField(verbose_name=_("فعال / غیرفعال"))    
    
    class Meta:
        verbose_name = 'دسته بندی'
        verbose_name_plural = 'دسته بندی ها'
        
    def __str__(self):
        return self.title
    
    
class Product_Brands(models.Model):
    title = models.CharField(verbose_name=_("عنوان"), max_length=150)
    url_title = models.CharField(verbose_name=_("عنوان"), max_length=150)
    is_active = models.BooleanField(verbose_name=_("فعال / غیرفعال"))    

    class Meta:
        verbose_name = 'برند'
        verbose_name_plural = 'برندها'

    def __str__(self):
        return self.title
    


class Product_Home_Page(models.Model):
    title = models.CharField(verbose_name=_("عنوان"), max_length=150)
    price = models.IntegerField(verbose_name=_("قیمت"))
    image = models.ImageField(verbose_name=_("تصویر") , upload_to="product/image")
    is_active = models.BooleanField(verbose_name='فعال / غیرفعال' , default=True)  
    category = models.ManyToManyField(Product_Category, verbose_name=_("دسته بندی")) 
    brands = models.ForeignKey(Product_Brands,related_name='products' ,verbose_name=_("برند"), on_delete=models.CASCADE ,null=True , blank=True)
    text_description = models.TextField(verbose_name=_("توضیحات"))

    class Meta:
        verbose_name = 'محصول'
        verbose_name_plural = 'محصولات'
        
    def __str__(self):
        return self.title
    
    
class Footer_link(models.Model):

    brand = models.CharField(verbose_name=_("دسته بندی"), max_length=150)
    
    def __str__(self):
        return self.brand
    
    class Meta:
        verbose_name = 'لینک'
        verbose_name_plural = 'لینک ها'
        
        
class Footer_Brands_link(models.Model):
    brand = models.CharField(verbose_name=_("دسته بندی"), max_length=150)
    
    def __str__(self):
        return self.brand
    
    class Meta:
        verbose_name ='لینک برند'
        verbose_name_plural = 'لینک برندها'