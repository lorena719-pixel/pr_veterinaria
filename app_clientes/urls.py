from django.urls import path
from . import views
app_name = 'clientes'
urlpatterns = [
    path('registro/', views.registro, name='registro'),
    path('veterinarios/', views.veterinarios, name='veterinarios'),
]
