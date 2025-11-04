from django import forms

from .models import Diplom


class DiplomForm(forms.ModelForm):
    class Meta:
        model = Diplom
        fields = ( 'reg_number', 'name',
                  'grant_date',
                  'sex', 'add_date', 'year')
