from django.urls import path
from . import views

app_name = 'diplom_spo'

urlpatterns = [
<<<<<<< HEAD
    path('', views.index, name='index'),
    path('<int:pk>/', views.diplom_detail, name='detail'),
    path('<int:pk>/edit/', views.diplom_edit, name='edit'),
    path('create/', views.diplom_create, name='create'),
=======
    path('', views.diplom_list, name='index'),
    path('edit/<int:pk>/', views.diplom_edit, name='diplom_edit'),
    path('add/', views.diplom_create, name='diplom_create'),
>>>>>>> 0963acb87e05423018974b92a5d23be78db78a4b
]
