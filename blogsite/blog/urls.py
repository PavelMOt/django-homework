
from django.urls import path
from .views import home, about, post

urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('post/', post, name='post'),
]
