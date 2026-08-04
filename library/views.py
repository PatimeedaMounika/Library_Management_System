from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, Student, IssueBook
from .forms import BookForm, StudentForm, IssueBookForm
from django.db.models import Sum

# ================= HOME =================

def home(request):

    total_books = Book.objects.count()
    total_students = Student.objects.count()
    issued_books = IssueBook.objects.filter(returned=False).count()

    available_books = Book.objects.aggregate(
        total=Sum('available')
    )['total'] or 0

    context = {
        'total_books': total_books,
        'total_students': total_students,
        'issued_books': issued_books,
        'available_books': available_books,
    }

    return render(request, 'home.html', context)


# ================= BOOKS =================

# View Books
def view_books(request):
    books = Book.objects.all()
    return render(request, 'view_books.html', {'books': books})


# Add Book
def add_book(request):

    if request.method == "POST":
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('view_books')

    else:
        form = BookForm()

    return render(request, 'add_book.html', {'form': form})


# Update Book
def update_book(request, id):

    book = get_object_or_404(Book, id=id)

    if request.method == "POST":

        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect('view_books')

    else:
        form = BookForm(instance=book)

    return render(request, 'update_book.html', {'form': form})


# Delete Book
def delete_book(request, id):

    book = get_object_or_404(Book, id=id)
    book.delete()

    return redirect('view_books')


# Search Book
def search_book(request):

    query = request.GET.get('q')

    if query:
        books = Book.objects.filter(title__icontains=query)
    else:
        books = Book.objects.all()

    return render(request, 'search_book.html', {
        'books': books,
        'query': query
    })


# ================= STUDENTS =================

# View Students
def view_students(request):

    students = Student.objects.all()

    return render(request, 'view_students.html', {
        'students': students
    })


# Add Student
def add_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('view_students')

    else:

        form = StudentForm()

    return render(request, 'add_student.html', {
        'form': form
    })


# ================= ISSUE BOOK =================

# Issue Book
def issue_book(request):

    if request.method == "POST":

        form = IssueBookForm(request.POST)

        if form.is_valid():

            issue = form.save(commit=False)

            # Check availability
            if issue.book.available > 0:

                issue.book.available -= 1
                issue.book.save()

                issue.save()

                return redirect('view_issued_books')

    else:

        form = IssueBookForm()

    return render(request, 'issue_book.html', {
        'form': form
    })


# View Issued Books
def view_issued_books(request):

    issues = IssueBook.objects.all()

    return render(request,
                  'view_issued_books.html',
                  {'issues': issues})

# Return Book
def return_book(request, id):

    issue = get_object_or_404(IssueBook, id=id)

    if not issue.returned:
        issue.returned = True

        # Increase available books by 1
        issue.book.available += 1
        issue.book.save()

        issue.save()

    return redirect('view_issued_books')