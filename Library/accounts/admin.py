from django.contrib import admin
from .models import Profile, BorrowRecord

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'is_student')
    search_fields = ('user__username',)

@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ('student', 'book', 'borrow_date', 'returned')
    list_filter = ('returned', 'borrow_date')
    search_fields = ('student__username', 'book__title')
