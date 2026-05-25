from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import News

def News_page(request):
    news_list = News.objects.all()
    print(news_list[0].news_image)
    return render(request, 'news.html', {'news_list': news_list})
