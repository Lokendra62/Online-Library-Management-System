from django.urls import path
from . import views

urlpatterns = [
    path('',views.student_home,name='student_home'),
    path('signup/', views.signup_view, name='student_signup'),
    path('login/', views.login_view, name='student_login'),
    path('books/', views.book_list, name='student_books'),
    path('profile/', views.profile_view, name='student_profile'),
    path('borrow/<int:book_id>/', views.borrow_book, name='borrow_book'),
    path('logout/', views.student_logout, name='student_logout'),
]
