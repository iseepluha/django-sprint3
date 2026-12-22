from django.shortcuts import render


def about(request):
    """Страница с информацией о проекте."""
    template = 'pages/about.html'
    return render(request, template)


def rules(request):
    """Страница c правилами."""
    template = 'pages/rules.html'
    return render(request, template)
