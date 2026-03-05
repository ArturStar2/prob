from django.contrib import admin
from django.urls import path
from pril import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='login'),
    path('guest', views.guest_products, name='guest_products'),
]