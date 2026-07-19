from django.shortcuts import render
from django.views.generic import TemplateView , ListView
from shop_product.models import Product_Home_Page , Footer_link , Footer_Brands_link
# Create your views here.

class Home_Product_Page(TemplateView):
    template_name = "Home_product/Home.html"
    model = Product_Home_Page

class product_list(ListView):
    template_name = "component/product_list.html"
    model = Product_Home_Page
    paginate_by = 3
    context_object_name = "products"
    
    def get_queryset(self):
        return Product_Home_Page.objects.filter(is_active = True)
    
    

def component_render_partial(request):
    return render(request , 'shrade/componen_header_site.html')

def component_render_partial_footer(request):
    footer_category = Footer_link.objects.all()
    footer_brand = Footer_Brands_link.objects.all()
    return render(request , 'componen_footer_site.html' , {'footers_category':footer_category , 'footers_brand': footer_brand})