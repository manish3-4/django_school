from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('userForm/', views.userform),
    path('numForm/', views.numform),
    path('operate/', views.operate),
    path('signup/', views.userInput)
]

