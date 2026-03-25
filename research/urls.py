from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page),
    path('ask/', views.ask_query),
    path('history/', views.get_history),
]