from django import forms
from .models import mymodel

class mymodelForm(forms.Form):
    chai_varity = forms.ModelChoiceField(queryset = mymodel.objects.all() , label = "select chai varity")
