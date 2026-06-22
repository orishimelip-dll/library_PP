from django import forms
from .models import Book, Reader, Issue
from datetime import date
from django.contrib.auth.forms import AuthenticationForm

class CustomLoginForm(AuthenticationForm):
    class Meta:
        fields = ['username', 'password']

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите название книги'}),
        }
        labels = {
            'title': 'Название книги',
        }

class ReaderForm(forms.ModelForm):
    class Meta:
        model = Reader
        fields = ['ticketnumber', 'fullname', 'birthdate', 'address', 'phone']
        widgets = {
            'ticketnumber': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Номер читательского билета'}),
            'fullname': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ФИО полностью'}),
            'birthdate': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Адрес'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Телефон'}),
        }
        labels = {
            'ticketnumber': 'Номер билета',
            'fullname': 'ФИО',
            'birthdate': 'Дата рождения',
            'address': 'Адрес',
            'phone': 'Телефон',
        }


class IssueForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = ['readercode', 'copycode', 'issuedate', 'employeecode']
        widgets = {
            'readercode': forms.Select(attrs={'class': 'form-control'}),
            'copycode': forms.Select(attrs={'class': 'form-control'}),
            'issuedate': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'employeecode': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'readercode': 'Читатель',
            'copycode': 'Экземпляр книги',
            'issuedate': 'Дата выдачи',
            'employeecode': 'Сотрудник',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['issuedate'].initial = date.today()