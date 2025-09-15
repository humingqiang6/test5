from django.shortcuts import render
from django.http import HttpResponse

def my_template_view(request):
    """
    A simple Django view that renders a template.
    """
    context = {
        'title': 'My Django Page',
        'message': 'Hello from Django!',
    }
    return render(request, 'my_template.html', context)

def another_view(request):
    """
    Another example view that returns a simple HttpResponse.
    """
    return HttpResponse("This is another view!")

# This is a placeholder for the template that would be rendered
# In a real Django project, you would have a templates directory
# with 'my_template.html' in it.