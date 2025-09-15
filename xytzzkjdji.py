from django.shortcuts import render

def my_view(request):
    # Sample context data
    context = {
        'title': 'My Django Page',
        'message': 'Hello from Django!',
    }
    # Render the template with the context
    return render(request, 'my_template.html', context)