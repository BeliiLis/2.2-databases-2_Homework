from django.shortcuts import render
from .models import Article

def articles_list(request):
    articles = Article.objects.all().prefetch_related('scopes__tag')
    return render(request, 'articles/news.html', {'object_list': articles})