# chatapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.chat_page, name='chat_page'),
    path('register/', views.register_page, name='register'),
]