from django.http import Http404
from django.shortcuts import render

from .models import Article


def archive(request):
    posts = Article.objects.select_related('author').order_by('-created_date', '-pk')
    return render(request, 'archive.html', {'posts': posts})


def get_article(request, article_id):
    try:
        post = Article.objects.select_related('author').get(id=article_id)
    except Article.DoesNotExist as exc:
        raise Http404('Статья не найдена') from exc
    return render(request, 'article.html', {'post': post})
