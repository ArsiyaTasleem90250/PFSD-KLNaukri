from django import forms
from .models import *
class UserForm1(forms.ModelForm):
    class Meta:
        model = useraccount
        fields = ('first_name','last_name','email','phonenumber','role')