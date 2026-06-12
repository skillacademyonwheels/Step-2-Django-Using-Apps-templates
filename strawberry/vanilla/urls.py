
from django.urls import path
from . import views

# localhost:8000/vanilla/
# localhost:8000/vanilla/order
urlpatterns = [
    path('', views.home, name='vanilla_home'),
    path('order/', views.order, name='vanilla_order'),
]