from django import forms

from .models import Diplom


class DiplomForm(forms.ModelForm):
    class Meta:
        model = Diplom
<<<<<<< HEAD
        fields = ( 'reg_number', 'name',
                  'grant_date',
                  'sex', 'add_date', 'year')
=======
        fields = ('org_name', 'qualification', 'ser_number', 'reg_number', 
                  'grant_date', 'student_name', 'speciality', 'chairman',
                  'supervisor', 'year', 'copy', )
>>>>>>> 0963acb87e05423018974b92a5d23be78db78a4b
