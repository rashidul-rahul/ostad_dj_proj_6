from django.http import HttpResponse
from django.shortcuts import render


def test_view(request):
    return render(request, 'test.html')


def todo_view(request):
    return render(request, 'todo/todo.html')
