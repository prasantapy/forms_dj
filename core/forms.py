from core.models import user_details
from django import forms

class form_model(forms.ModelForm):
    class Meta:
        model = user_details
        fields =['id','name','age','email']
