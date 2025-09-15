from django.shortcuts import render
from django.http import HttpResponse

def welcome_view(request):
    """
    A Django view that renders a welcome template.
    """
    context = {
        'name': 'User'
    }
    return render(request, 'welcome.html', context)

def home_view(request):
    """
    A simple home view that returns a HttpResponse.
    """
    return HttpResponse("Welcome to the Django application!")
