from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name="home"),
    path('authors/',views.author_List,name="authorlist"),
    path('authors/create/',views.author_Form,name="authorform"),
    path('authors/update/<int:pk>/', views.update_author, name='update-author'),
    path('books/update/<int:pk>/', views.update_Book, name='update-book'),
    path('books/',views.book_List,name="booklist"),
    path('books/create/',views.book_Form,name="bookform"),
    path('export-books/', views.export_books_excel, name='export-books'),
    path("delete/<int:pk>/",views.del_book,name="del_book"),
    path("delete/<int:pk>/",views.del_author,name="del_author"),
    
]
