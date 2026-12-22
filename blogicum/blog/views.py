from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from blog.models import Category, Post

POSTS_LIMIT = 5


def index(request):
    """Главная страница: пять последних опубликованных постов."""
    post_list = Post.objects.select_related(
        'category',
        'author',
        'location'
    ).filter(
        pub_date__lte=timezone.now(),
        is_published=True,
        category__is_published=True
    )[:POSTS_LIMIT]

    context = {'post_list': post_list}
    return render(request, 'blog/index.html', context)


def category_posts(request, category_slug):
    """Страница категории: опубликованные посты выбранной категории.

    Возвращает 404, если категория не найдена или снята с публикации.
    """
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )

    post_list = Post.objects.select_related(
        'category',
        'author',
        'location'
    ).filter(
        category__slug=category_slug,
        pub_date__lte=timezone.now(),
        is_published=True
    )

    context = {
        'category': category,
        'post_list': post_list
    }

    return render(request, 'blog/category.html', context)


def post_detail(request, id):
    """Страница отдельного поста по его id.

    Возвращает 404, если пост не найден, не опубликован, имеет дату
    публикации в будущем или относится к снятой с публикации категории.
    """
    post = get_object_or_404(
        Post,
        ~(
            Q(pub_date__gt=timezone.now())
            | Q(is_published=False)
            | Q(category__is_published=False)
        ),
        pk=id
    )

    context = {'post': post}
    return render(request, 'blog/detail.html', context)
