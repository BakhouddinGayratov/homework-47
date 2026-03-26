from django.urls import path
from .views import book_detail,book_list

urlpatterns = [
    path("detail/<int:pk>/",book_detail,name = 'book_detail'),
    path('', book_list, name='book_list'),
]

