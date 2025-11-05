from django.contrib import admin
from .models import Diplom


@admin.register(Diplom)
class DiplomAdmin(admin.ModelAdmin):
    list_display = ('pk', 'reg_number', 'name',
                  'grant_date',
                  'sex', 'add_date','year', )
    search_fields = ('reg_number', 'year',)
