from django.shortcuts import render, get_object_or_404

# Create your views here.

from django.shortcuts import render
from .models import Book


def book_detail(request,pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'book_detail.html', {'book': book})


def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})
