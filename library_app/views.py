from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages
from .models import Book, Reader, Issue, Copy, Employee
from .forms import BookForm, ReaderForm, IssueForm

#для логинов

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect
from django.contrib import messages


def user_login(request):
    """Вход в систему"""
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.username}!')

            # Перенаправление в зависимости от группы
            if user.groups.filter(name='Директор').exists():
                return redirect('index')
            elif user.groups.filter(name='Библиотекарь').exists():
                return redirect('issue_list')
            else:
                return redirect('book_list')
        else:
            messages.error(request, 'Неверное имя пользователя или пароль')
    else:
        form = AuthenticationForm()

    return render(request, 'library_app/login.html', {'form': form})


def user_logout(request):
    """Выход из системы"""
    logout(request)
    messages.info(request, 'Вы вышли из системы')
    return redirect('login')


def index(request):
    books_count = Book.objects.count()
    readers_count = Reader.objects.count()
    issues_count = Issue.objects.count()
    copies_count = Copy.objects.count()
    context = {
        'books_count': books_count,
        'readers_count': readers_count,
        'issues_count': issues_count,
        'copies_count': copies_count,
    }
    return render(request, 'library_app/index.html', context)

# CRUD для книг
#@login_required(login_url='/login/') и  нужны для корректной работы авторизации
#используется на всех методах кроме методов логина и index
@login_required(login_url='/login/')
def book_list(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'library_app/book_list.html', {'books': books})

@login_required(login_url='/login/')
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Книга успешно добавлена!')
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'library_app/book_form.html', {'form': form, 'title': 'Добавить книгу'})

@login_required(login_url='/login/')
def book_edit(request, pk):
    book = get_object_or_404(Book, code=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Книга успешно обновлена!')
            return redirect('book_list')
    else:
        form = BookForm(instance=book)
    return render(request, 'library_app/book_form.html', {'form': form, 'title': 'Редактировать книгу'})


@login_required(login_url='/login/')
def book_delete(request, pk):
    book = get_object_or_404(Book, code=pk)
    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Книга успешно удалена!')
        return redirect('book_list')
    return render(request, 'library_app/book_confirm_delete.html', {'object': book})

# CRUD для читателей
@login_required(login_url='/login/')
def reader_list(request):
    readers = Reader.objects.all().order_by('fullname')
    return render(request, 'library_app/reader_list.html', {'readers': readers})

@login_required(login_url='/login/')
def reader_create(request):
    if request.method == 'POST':
        form = ReaderForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Читатель успешно добавлен!')
            return redirect('reader_list')
    else:
        form = ReaderForm()
    return render(request, 'library_app/reader_form.html', {'form': form, 'title': 'Добавить читателя'})

@login_required(login_url='/login/')
def reader_edit(request, pk):
    reader = get_object_or_404(Reader, code=pk)
    if request.method == 'POST':
        form = ReaderForm(request.POST, instance=reader)
        if form.is_valid():
            form.save()
            messages.success(request, 'Данные читателя обновлены!')
            return redirect('reader_list')
    else:
        form = ReaderForm(instance=reader)
    return render(request, 'library_app/reader_form.html', {'form': form, 'title': 'Редактировать читателя'})

@login_required(login_url='/login/')
def reader_delete(request, pk):
    reader = get_object_or_404(Reader, code=pk)
    if request.method == 'POST':
        reader.delete()
        messages.success(request, 'Читатель удален!')
        return redirect('reader_list')
    return render(request, 'library_app/reader_confirm_delete.html', {'object': reader})

# Выдачи книг
@login_required(login_url='/login/')
def issue_list(request):
    issues = Issue.objects.select_related('readercode', 'copycode', 'employeecode').all().order_by('-issuedate')
    return render(request, 'library_app/issue_list.html', {'issues': issues})

@login_required(login_url='/login/')
def issue_create(request):
    if request.method == 'POST':
        form = IssueForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Выдача оформлена')
            return redirect('issue_list')
    else:
        form = IssueForm()
    form.fields['copycode'].queryset = Copy.objects.all()
    form.fields['employeecode'].queryset = Employee.objects.all()

    return render(request, 'library_app/issue_form.html', {'form': form, 'title': 'Оформить выдачу'})

@login_required(login_url='/login/')
def issue_return(request, pk):
    issue = get_object_or_404(Issue, code=pk)
    if issue.returndate is None:  # Если книга еще не возвращена
        from datetime import date
        issue.returndate = date.today()
        issue.save()
        messages.success(request, f'Книга "{issue.copycode.inventorynumber}"возврат оформлен')
    else:
        messages.warning(request, 'Эта книга уже была возвращена ранее')
    return redirect('issue_list')
