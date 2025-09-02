from django.shortcuts import render,get_object_or_404
from .models import Category,News
# Create your views here.


def index(request):

    ctgs = Category.objects.filter(is_menu = True)
    news = News.objects.all().order_by('-date')


    ctx = {
        'ctgs' :  ctgs,
        'big_new':news[0],
        'news':news[1:],
        'svejiy':News.objects.all().order_by('-id')[:8]
    }
    return render(request,'pages/index.html',ctx)

def category(request,slug):
        ctgs = Category.objects.filter(is_menu=True),
        # one_ctg = get_object_or_404(Category, slug=slug)
        one_ctg = Category.objects.get(slug=slug)
        ctg_news = News.objects.filter(ctg = one_ctg).order_by("-date")
        ctx = {
            'ctgs': ctgs,
            'one_ctg':one_ctg,
            'svejiy': News.objects.all().order_by('-id')[:8],
            'ctg_news':ctg_news
        }
        return render(request,'pages/category.html',ctx,)



def contact(request):
    ctgs = Category.objects.filter(is_menu=True)
    ctx = {
        'ctgs': ctgs,
        'svejiy': News.objects.all().order_by('-id')[:8]

    }
    return render(request,'pages/contact.html',ctx)

def search(request):
    ctgs = Category.objects.filter(is_menu=True)
    ctx = {
        'ctgs': ctgs,
        'svejiy': News.objects.all().order_by('-id')[:8]
    }
    return render(request,'pages/search.html',ctx)

def view(request,pk):
    ctgs = Category.objects.filter(is_menu=True)

    new = News.objects.get(id=pk)


    ctx = {
        'ctgs': ctgs,
        'svejiy': News.objects.all().order_by('-id')[:8],
        'new':new
    }
    return render(request,'pages/view.html',ctx)