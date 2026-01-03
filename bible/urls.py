from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('bible/', views.bible_home, name='bible_home'),
]
