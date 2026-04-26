from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
path('sucesso/', views.sucesso, name='sucesso'),
]


from django.urls import path
from . import views

urlpatterns = [
    path('ficha-botox/', views.ficha_botox, name='ficha_botox'),
]