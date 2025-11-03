from django.http import HttpResponse
from django.shortcuts import render


def test_view(request):
    return render(request, 'test.html')


def todo_view(request):
    print("request_data:", request.method)
    return render(request, 'todo/todo.html')


def testing_post(request):
    if request.method == "POST":
        print(request.POST.get("title"))
        print(request.POST.get("image"))
        print(request.FILES)
    return HttpResponse("received")
