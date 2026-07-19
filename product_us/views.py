from django.shortcuts import render , get_object_or_404 , redirect
from django.views.generic import ListView , DetailView , TemplateView
from shop_product.models import Product_Home_Page , Product_Category , Product_Brands
from django.db.models import Count
from django.contrib import messages

# def gruop_list(custom_list , size):
#     gruoped_list = []
#     for i in range(0 , len(custom_list) , size):
#         gruoped_list.append(custom_list[i:i + size])
#     return gruoped_list

class Product_List_All(ListView):
    template_name = 'product_list.html'
    model = Product_Home_Page
    paginate_by = 2
    context_object_name = "products"

    def get_queryset(self):
        queryset = Product_Home_Page.objects.filter(is_active = True)
        
        cat_slug = self.kwargs.get('cat')
        
        if cat_slug:
            queryset = queryset.filter(category__url_title = cat_slug)
            
        brand_slug = self.kwargs.get('brand')
        
        if brand_slug:
            queryset = queryset.filter(brands__url_title = brand_slug)
        
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(title__icontains = search_query)
            
        return queryset
    
    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     queryset = self.get_queryset()
    #     context['products'] = gruop_list(list(queryset),size=5)
    #     return context

class Product_Detail(DetailView):
    template_name = "product_detail.html"
    model = Product_Home_Page
    context_object_name = 'product'
    
    def get_object(self, queryset=None):
        title = self.kwargs.get('title')
        return get_object_or_404(self.model , title=title)
    
    
def add_to_cart(request,product_id):
    product= get_object_or_404(Product_Home_Page , id=product_id)
    cart = request.session.get('cart',{})
    
    product_str_id = str(product_id)
    
    if product_str_id in cart:
        cart[product_str_id]['quantity'] += 1
    else:
        cart[product_str_id]={
            'title':product.title,
            'price':product.price,
            'image_url':product.image.url,
            'quantity' : 1
            }
        
    request.session['cart']=cart
    messages.success(request,f'به سبد خرید شما اضافه شد {product.price}')
    return redirect('cart_page')

def cart_page(request):
    cart = request.session.get('cart', {})
    
    cart_list = []
    total_price = 0
    
    for key, value in cart.items():
        item_data = value.copy()
        item_data['id'] = key
        cart_list.append(item_data)
        
        # محاسبه مبلغ نهایی
        total_price += item_data.get('price', 0) * item_data.get('quantity', 1)
        
    return render(request, 'cart.html', {
        'cart_list': cart_list,
        'total_price': total_price
    })

    
    


def remove_cart_user(request, product_id):
    cart = request.session.get('cart', {})
    
    # تبدیل product_id به رشته (چون کلیدهای سشن معمولاً رشته هستند)
    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]  # محصول را از دیکشنری حذف می‌کند
        request.session['cart'] = cart  # ذخیره تغییرات در سشن
        request.session.modified = True # به جنگو می‌گوید که سشن تغییر کرده
        
    return redirect('cart_page') # کاربر را به صفحه سبد خرید برمی‌گرداند


def categories_page(request):
    category = Product_Category.objects.filter(is_active = True)
    return render(request , 'component/category.html' , {'categories':category})

def brands_page(request):
    brand = Product_Brands.objects.filter(is_active = True).annotate(product_count=Count('products'))
    return render(request , 'component/brands.html' , {'brands':brand})