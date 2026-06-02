from django import forms

class InputFormSearch(forms.Form):
    inputSearch = forms.CharField()

from django.forms import ModelForm
from inventario.models import Item, Contador

class ContadorForm(ModelForm):
    class Meta:
        model = Contador
        fields = ["total"]

class ItemForm(ModelForm):
    class Meta:
        model = Item
        fields = ["name","description","fecha", "img"]

    def __init__(self, *args, user, **kwargs):
        self.user = user
        return super().__init__(*args,**kwargs)