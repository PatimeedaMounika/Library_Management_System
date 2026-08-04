from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('books/', views.view_books, name='view_books'),

    path('add-book/', views.add_book, name='add_book'),

    path('update-book/<int:id>/', views.update_book, name='update_book'),

    path('delete-book/<int:id>/', views.delete_book, name='delete_book'),

    path('search-book/', views.search_book, name='search_book'),

    path('students/', views.view_students, name='view_students'),

    path('add-student/', views.add_student, name='add_student'),

    path('issue-book/', views.issue_book, name='issue_book'),

    path('issued-books/', views.view_issued_books, name='view_issued_books'),

    path('return-book/<int:id>/', views.return_book, name='return_book'),
]