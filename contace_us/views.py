from django.shortcuts import render
from .forms import Person_Contact_Us
from .models import Adress_Site
# Create your views here.
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from django.views.generic import TemplateView

class Contact_Person(CreateView):
    template_name = 'contact_person.html'
    form_class = Person_Contact_Us
    success_url = reverse_lazy('contact_us')
    

def name_site(request):
    value = Adress_Site.objects.all()
    context = {
        'values':value
    }
    
    return render(request , 'about_site.html' , context)