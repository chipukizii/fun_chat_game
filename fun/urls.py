from django.urls import path
from . import views

urlpatterns = [
    path('', views.fun_roast, name='fun_roast'),
    path('generate/', views.generate_fun, name='generate_fun'),
    path('', views.fun_roast, name='fun_roast'),
    path('generate/', views.generate_fun, name='generate_fun'),
    #path('generate/image/', views.generate_fun_image, name='generate_fun_image'),
]


