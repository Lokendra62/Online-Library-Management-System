from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from libapp.models import Book
from .models import BorrowRecord, Profile

def student_home(request):
    return render(request, "accounts/home.html")

def book_list(request):
    query = request.GET.get('q', '')
    if query:
        books = Book.objects.filter(title__icontains=query)
    else:
        books = Book.objects.all()
    return render(request, 'accounts/book_list.html', {'books': books})

# Student Signup View
def signup_view(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        user = form.save()

        Profile.objects.create(user=user, is_student=True)
       
        login(request, user)
        return redirect('student_books')
    return render(request, 'accounts/signup.html', {'form': form})


def login_view(request):
    form = AuthenticationForm(data=request.POST or None)
    if form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect('student_books')
    return render(request, 'accounts/login.html', {'form': form})


@login_required(login_url='student_login')
def books_list(request):
    query = request.GET.get('q', '')
    books = Book.objects.filter(title__icontains=query)if query else Book.objects.all()
    return render(request, 'accounts/books_list.html', {'books': books})


@login_required(login_url='student_login')
def borrow_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    already_borrowed = BorrowRecord.objects.filter(student=request.user, book=book, returned=False).exists()
    if not already_borrowed:
        BorrowRecord.objects.create(student=request.user, book=book)
    
    return redirect('student_profile')


@login_required(login_url='student_login')
def profile_view(request):
    borrowed = BorrowRecord.objects.filter(student=request.user)
    return render(request, 'accounts/profile.html', {'borrowed': borrowed})


def student_logout(request):
    logout(request)
    return redirect('student_home')
