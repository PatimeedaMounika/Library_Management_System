from django import forms
from .models import Book, Student, IssueBook


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'


class IssueBookForm(forms.ModelForm):
    class Meta:
        model = IssueBook
        fields = '__all__'

        widgets = {
            'issue_date': forms.DateInput(attrs={'type': 'date'}),
            'return_date': forms.DateInput(attrs={'type': 'date'}),
        }