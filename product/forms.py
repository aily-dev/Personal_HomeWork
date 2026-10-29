from django.forms import ModelForm

from .models import Products

class ProductFormModel(ModelForm):

    class Meta:

        model = Products

        fields = "__all__"