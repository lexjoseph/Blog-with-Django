from django.shortcuts import render


# Create your views here.

posts = [
    {
        'title': 'Post Title',
        'author': 'Lex',
        'content': 'Post Content'
    },
    {
        'title': 'Post Title',
        'author': 'Midenlex',
        'content': 'Post Content'

    }]

def home(request):
    context = {
        'posts': posts
    }
    return render(request, "blog/home.html", context)

def about(request):
    return render(request, "blog/about.html", {'title': 'About'})


