import openpyxl
from django.shortcuts import render,redirect,get_object_or_404
from .models import Author,Book,BorrowRecord
from libapp.forms import AuthorForm,BookForm
from django.core.paginator import Paginator

from django.http import HttpResponse
from .models import Book 

# Create your views here.

def home(request):
    return render(request,'base.html')


def author_List(request):
    authors=Author.objects.all()
    return render(request,'authorlist.html',{'authors':authors})



def author_Form(request):
    if request.method == 'POST':
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('authorlist')  # Make sure 'authorlist' is defined in urls.py
    else:
        form = AuthorForm()
    
    return render(request, 'authorform.html', {'form': form})


def update_author(request,pk):
      author =get_object_or_404(Author,pk=pk)
      form = AuthorForm(request.POST or None, instance=author)
      if form.is_valid():
         form.save()
         return redirect('authorlist')
      return render(request, 'authorform.html', {'form': form})


def book_List(request):
    bt=request.GET.get("search")
    if bt:
            ser=Book.objects.filter(title__icontains=bt)
    else:
        ser=Book.objects.all()
               
    paginator=Paginator(ser,2)
    page=request.GET.get('page')
    books=paginator.get_page(page)
    
    return render(request,"booklist.html",{"books":books, "search":bt,})


def book_Form(request):
    if request.method =='POST':
        form=BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('booklist')
    else:
        form=BookForm()
           
    return render(request,'bookform.html',{'form':form})

def update_Book(request,pk):
      bok =get_object_or_404(Book,pk=pk)
      form = BookForm(request.POST or None, instance=bok)
      if form.is_valid():
            form.save()
            return redirect('booklist')
      return render(request,'bookform.html',{'form':form})
    
def del_book(request, pk):
    book = Book.objects.filter(pk=pk).first()
    if book:
        book.delete()
    return redirect('booklist')

def del_author(request,pk):
    dlt=get_object_or_404(Author,pk=pk)
    dlt.delete()
    return redirect("authorlist")
    
    
    
    
    
def export_books_excel(request):
    wb=openpyxl.Workbook()
    ws=wb.active
    ws.title="Books"
    
    #headers row
    ws.append(['Title','genre','published date','author name','author email'])
    books=Book.objects.select_related('author').all()
    for book in books:
        ws.append([
        book.title,
        book.genre,
        book.published_date.strftime("%Y-%m-%d"),
        book.author.name,
        book.author.email])  
        
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=library_books.xlsx'
    wb.save(response)
    return response