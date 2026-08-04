from django.db import models

class Book(models.Model):
    book_id = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    quantity = models.IntegerField()
    available = models.IntegerField()

    def __str__(self):
        return self.title
    
class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    branch = models.CharField(max_length=50)
    year = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.name
    
class IssueBook(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    issue_date = models.DateField()
    return_date = models.DateField()

    returned = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.student.name} - {self.book.title}"