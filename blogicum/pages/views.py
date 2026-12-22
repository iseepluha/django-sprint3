from django.shortcuts import render


def about(request):
    """Страница с информацией о проекте."""
    return render(request, 'pages/about.html')


def rules(request):
    """Страница c правилами."""
    return render(request, 'pages/rules.html')
