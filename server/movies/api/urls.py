from django.urls import path
from . import views

urlpatterns = [
    path('actors/', views.ActorView.as_view()),
    path('viewers/', views.ViewerView.as_view()),
    path('movies/', views.MoviesView.as_view())
]

