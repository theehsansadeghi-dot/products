from django import forms
from .models import Person_Contact

class Person_Contact_Us(forms.ModelForm):
    class Meta:
        model = Person_Contact
        
        fields = ['full_name' , 'email' , 'text_person']
        
        widgets = {
            'full_name' : forms.TextInput(attrs={
                'class':'input',
                'placeholder':'نام و نام خانوادگی خود را وارد کنید'
            }),
            'email' : forms.EmailInput(attrs={
                'class':'input1',
                'placeholder':'ایمیل خود را وارد کنید '
            }),
            'text_person' : forms.Textarea(attrs={
                'class':'textarea',
                'placeholder':'متن خود را وارد کنید'
            })
        }

        labels = {
            'full_name' : 'نام و نام خانوادگی',
            'email' : 'ایمیل',
            'text_person':'متن کاربر'
        }