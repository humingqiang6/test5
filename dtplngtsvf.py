from django.shortcuts import render
from django.http import HttpResponse

def my_template_view(request):
    """
    A simple Django view that renders a template.
    """
    context = {
        'message': 'Hello from Django!',
        'user': request.user if request.user.is_authenticated else 'Guest'
    }
    return render(request, 'my_template.html', context)

def another_view(request):
    """
    Another example view that renders a different template.
    """
    data = {
        'items': ['apple', 'banana', 'orange'],
        'count': 3
    }
    return render(request, 'another_template.html', data)