from django.urls import path
from . import views
app_name = 'mascotas'
urlpatterns = [
    path('adopcion/', views.adopcion, name='adopcion'),
    path('citas/', views.citas, name='citas'),
]
