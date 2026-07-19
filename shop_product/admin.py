from django.contrib import admin
from . models import Product_Home_Page , Product_Category , Product_Brands , Footer_Brands_link , Footer_link
# Register your models here.




admin.site.register(Product_Home_Page)
admin.site.register(Product_Category)
admin.site.register(Product_Brands)
admin.site.register(Footer_link)
admin.site.register(Footer_Brands_link)



