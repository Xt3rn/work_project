from django.contrib import admin
from .models import Diplom


@admin.register(Diplom)
class DiplomAdmin(admin.ModelAdmin):
<<<<<<< HEAD
    list_display = ('pk', 'reg_number', 'name',
                  'grant_date',
                  'sex', 'add_date','year', )
    search_fields = ('reg_number', 'year',)
=======
    list_display = ('pk', 'org_name', 'qualification', 'ser_number', 'reg_number', 
                  'grant_date', 'student_name', 'speciality', 'chairman',
                  'supervisor', 'year', 'copy', )
    search_fields = ('student_name', 'org_name', 'year',)
>>>>>>> 0963acb87e05423018974b92a5d23be78db78a4b
