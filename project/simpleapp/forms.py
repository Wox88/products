from django import forms
from .models import Product
from django.core.validators import ValidationError


class ProductForm(forms.ModelForm):
   class Meta:
       model = Product
       fields = [
           'name',
           'description',
           'category',
           'price',
           'quantity',
       ]

   def clean(self):
       cleaned_data = super().clean()
       description = cleaned_data.get("description")
       name = cleaned_data.get("name")
       
       if name == description:
           raise ValidationError(
               "Описание не должно быть идентичным названию."
           )

       return cleaned_data