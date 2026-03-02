from django.shortcuts import render, get_object_or_404
from .models import Post, Category, Adv
from django.db.models import Q



def home_page(request):
    hot_posts = Post.objects.all().order_by('-created_at')[:4]
    posts = Post.objects.all()
    advs = Adv.objects.all()
    context = {
        'hot_posts': hot_posts,
        'posts': posts,
        'advs': advs
    }
    return render(request, "index.html", context )

def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category=category).order_by('-created_at')
    advs = Adv.objects.all()
    context = {
        'category': category,
        'posts': posts,
        'advs': advs
    }
    return render(request, "news-by-category.html", context)

def search_page(request):
    advs = Adv.objects.all()
    context = {
        'advs': advs
    }
    return render(request, "search.html", context)

def search_results(request):
    query = request.GET.get('q')
    results = []
    advs = Adv.objects.all()
    if query:
        results = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )
    context = {
        'query': query,
        'results': results,
        'advs': advs
    }
    return render(request, "search-results.html", context)

def read_news_page(request, pk):
    post = get_object_or_404(Post, pk=pk)
    advs = Adv.objects.all()
    context = {
        'post': post,
        'advs': advs
    }
    return render(request, "read-news.html", context)

def all_news(request):
    posts = Post.objects.all()
    advs = Adv.objects.all()
    context = {
        'posts': posts,
        'advs': advs
    }
    return render(request, "all-news.html", context)


