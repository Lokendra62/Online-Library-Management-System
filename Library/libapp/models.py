from django.db import models

# Create your models here.

class Author(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField(max_length=50)
    bio=models.TextField(max_length=500)
    
    def __str__(self):
        return self.name
    
class Book(models.Model):
    title=models.CharField(max_length=50)
    genre=models.CharField(max_length=50)
    published_date=models.DateField()
    author=models.ForeignKey(Author,on_delete=models.CASCADE, related_name='book')
    
    def __str__(self):
        return self.title
    
class BorrowRecord(models.Model):
    user_name=models.CharField(max_length=50)
    book=models.ForeignKey(Book,on_delete=models.CASCADE,related_name='records')
    borrow_date=models.DateField()
    return_date=models.DateField(null=True,blank=True)
    
    def __str__(self):
        return self.user_name

