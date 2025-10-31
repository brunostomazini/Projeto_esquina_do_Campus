from django.urls import path, include
from .views import blogListView

urlpatterns = [
    path('', blogListView.as_view(), name="home"),
]