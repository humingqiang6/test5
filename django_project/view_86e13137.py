from django.shortcuts import render
from django.http import HttpResponse

def random_named_view(request):
    """
    A Django view in a randomly named file that renders a template
    """
    context = {
        'page_title': 'Random View',
        'content': 'This view is in a randomly named file',
        'random_file_name': 'view_86e13137.py'
    }
    return render(request, 'random_view_template.html', context)