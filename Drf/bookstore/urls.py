from django.urls import path
from .views import *

urlpatterns = [
    path('login/', loginview.as_view()),
    path('logout/', logoutview.as_view()),
    path('books/', books_list.as_view()),
    path('books/<int:pk>/', books_detail.as_view()),
    path('books/create/', books_create.as_view()),
    path('books/update/<int:pk>/', books_update.as_view()),
    path('books/delete/<int:pk>/', books_delete.as_view()),
    path('author/<int:pk>/books/', authors_book_list.as_view()),
]
