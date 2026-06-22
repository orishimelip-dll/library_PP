from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
#Авторизация
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
#Книги
    path('books/', views.book_list, name='book_list'),
    path('books/create/', views.book_create, name='book_create'),
    path('books/<int:pk>/edit/', views.book_edit, name='book_edit'),
    path('books/<int:pk>/delete/', views.book_delete, name='book_delete'),
#Читатели
    path('readers/', views.reader_list, name='reader_list'),
    path('readers/create/', views.reader_create, name='reader_create'),
    path('readers/<int:pk>/edit/', views.reader_edit, name='reader_edit'),
    path('readers/<int:pk>/delete/', views.reader_delete, name='reader_delete'),
#Выдачи
    path('issues/', views.issue_list, name='issue_list'),
    path('issues/create/', views.issue_create, name='issue_create'),
    path('issues/<int:pk>/return/', views.issue_return, name='issue_return'),
]