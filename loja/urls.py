from django.urls import path

from . import views

urlpatterns = [
    path('', views.vitrine, name='vitrine'),
    path('produto/<int:id>/', views.produto, name='produto'),
]
