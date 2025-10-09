from django.http import FileResponse
from django.shortcuts import render,get_object_or_404

# Create your views here.
from .models import Book,Category
def book_list(request):
    query = request.GET.get('q')  
    if query:
        books = Book.objects.filter(title__icontains=query) | Book.objects.filter(author__icontains=query)
    else:
        books = Book.objects.all()

    categories = Category.objects.all()
    return render(request, 'list.html', {'Book': books, 'categories': categories})

    
def book_details(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, 'book_details.html', {'book': book})

def view_book_pdf(request, id):
    book = get_object_or_404(Book, id=id)
    return FileResponse(book.document.open(), content_type='application/pdf')

def books_by_category(request, category_name):
    category = get_object_or_404(Category, name=category_name)
    books = Book.objects.filter(category=category)
    categories = Category.objects.all()  
    return render(request, 'list.html', {'Book': books, 'categories': categories})

