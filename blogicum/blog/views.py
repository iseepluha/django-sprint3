from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from blog.constants import POSTS_LIMIT
from blog.models import Category, Post


def get_published_posts(posts=Post.objects):
    """Вернуть опубликованные посты с уже подгруженными связями."""
    return posts.select_related(
        'category',
        'author',
        'location'
    ).filter(
        pub_date__lte=timezone.now(),
        is_published=True,
        category__is_published=True
    )


def index(request):
    """Главная страница: пять последних опубликованных постов."""
    context = {'post_list': get_published_posts()[:POSTS_LIMIT]}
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
    context = {
        'category': category,
        'post_list': get_published_posts(category.posts)
    }
    return render(request, 'blog/category.html', context)


def post_detail(request, id):
    """Страница отдельного поста по его id.
    Возвращает 404, если пост не найден, не опубликован, имеет дату
    публикации в будущем или относится к снятой с публикации категории.
    """
    post = get_object_or_404(get_published_posts(), pk=id)
    return render(request, 'blog/detail.html', {'post': post})
