from django.shortcuts import render
from django.http import HttpResponse

def template_view(request):
    """
    A Django view that renders a template.
    
    Args:
        request: The HTTP request object
        
    Returns:
        HttpResponse: A rendered template response
    """
    # Context data to pass to the template
    context = {
        'title': 'Django Template View',
        'message': 'Hello from the Django view!',
    }
    
    # Render the template with the context data
    return render(request, 'my_template.html', context)

def another_view(request):
    """
    Another example view that renders a different template.
    """
    context = {
        'items': ['Apple', 'Banana', 'Orange'],
        'user': {
            'name': 'John Doe',
            'email': 'john@example.com'
        }
    }
    return render(request, 'another_template.html', context)