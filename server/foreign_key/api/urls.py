from django.urls import path
from . import views

urlpatterns = [
    path('', views.MovieView.as_view()),
    path('actor/', views.ActorView.as_view()),
    path('viewers/', views.ViewerView.as_view()),
]